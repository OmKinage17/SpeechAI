"""Generate scientific figures and reports from completed, real inference CSV rows.

Run only after inference finishes: python -m model_evaluation.generate_graphs
This module never invokes the evaluator or changes its summary/audit artifacts.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import csv
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score, precision_recall_curve, roc_auc_score, roc_curve

from .report_generation import COUNTS, LABELS, PARAMETERS, SCOPE, UNITS, ground_truth, write_reports

METRICS = ('accuracy', 'precision', 'recall', 'f1')
COLORS = ('#0072B2', '#E69F00', '#009E73', '#CC79A7')


def compact_evidence(value, depth=0):
    """Bound report provenance; raw audit remains the authoritative detailed artifact."""
    if isinstance(value, dict):
        return {k: compact_evidence(v, depth+1) for k,v in value.items()
                if k not in {'before','after','verbatim_target_definition_functions','repeated_target_groups'}}
    if isinstance(value, list):
        return {'entry_count':len(value)}
    if isinstance(value, str) and len(value) > 1800:
        return value[:1800] + ' [truncated; see raw artifact]'
    return value


def inventory_evidence(source, frame):
    """Map original metadata IDs to hashes/identifiers; filter after inference only."""
    path = source.parent / 'audio_inventory.csv'
    if not path.exists():
        raise FileNotFoundError('audio_inventory.csv is required for leakage-filtered reporting')
    inventory = pd.read_csv(path, dtype=str, keep_default_na=False)
    train_hashes = set(inventory.loc[inventory.splits.str.split('|').map(lambda x: 'train' in x), 'sha256']) - {''}
    by_id = {}
    for row in inventory.to_dict('records'):
        for identifier in row['metadata_indices'].split('|'):
            if identifier:
                if identifier in by_id:
                    raise ValueError('Ambiguous metadata ID in audio inventory: ' + identifier)
                by_id[identifier] = row
    missing = set(frame.sample_id) - set(by_id)
    if missing:
        raise ValueError(f'{len(missing)} prediction IDs absent from inventory; cannot certify hash filtering')
    if any(not by_id[i]['sha256'] for i in frame.sample_id):
        raise ValueError('Missing audio SHA-256 in inventory; cannot certify hash filtering')
    excluded = frame.loc[frame.sample_id.map(lambda i: by_id[i]['sha256'] in train_hashes), ['sample_id','source_dataset','audio_path']].copy()
    excluded['sha256'] = excluded.sample_id.map(lambda i: by_id[i]['sha256'])
    excluded['reason'] = 'Complete audio file SHA-256 shared with reconstructed training split'
    filtered = frame.loc[~frame.sample_id.isin(excluded.sample_id)].copy()
    # Preserve all numeric CSV field text and row ordering while enriching the main file.
    with source.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle); fields = list(reader.fieldnames); rows = list(reader)
    for field in ('speaker_id','recording_id'):
        if field not in fields:
            fields.append(field)
        frame[field] = frame.sample_id.map(lambda i: by_id[i].get(field,''))
    for row in rows:
        for field in ('speaker_id','recording_id'):
            row[field] = by_id[row['sample_id']].get(field,'')
    temporary = source.with_suffix('.enriched.tmp')
    with temporary.open('w',encoding='utf-8',newline='') as handle:
        writer = csv.DictWriter(handle,fieldnames=fields); writer.writeheader(); writer.writerows(rows)
    os.replace(temporary,source)
    counts = []
    for dataset, group in list(frame.groupby('source_dataset',sort=True)) + [('Combined',frame)]:
        removed = int(group.sample_id.isin(excluded.sample_id).sum())
        counts.append(dict(dataset=dataset, full_diagnostic_samples=len(group), leakage_excluded_samples=removed,
                           leakage_filtered_samples=len(group)-removed))
    return filtered, excluded, pd.DataFrame(counts)


def divide(a, b):
    return float(a / b) if b else np.nan


def pairs(frame, parameter, variant='predicted', classification=False):
    actual = pd.to_numeric(frame['actual_' + parameter], errors='coerce').to_numpy(dtype=float)
    predicted = pd.to_numeric(frame[variant + '_' + parameter], errors='coerce').to_numpy(dtype=float)
    valid = np.isfinite(actual) & np.isfinite(predicted)
    if classification:
        valid &= actual >= 0
    return actual[valid], predicted[valid]


def regression_row(frame, parameter, variant):
    a, b = pairs(frame, parameter, variant)
    error = b - a
    n = len(a)
    mse = float(np.mean(error ** 2)) if n else np.nan
    sst = float(np.sum((a - a.mean()) ** 2)) if n else 0
    return dict(parameter=parameter, prediction_variant=variant, units=UNITS[parameter], n=n,
                excluded_pairs=len(frame)-n, mae=float(np.mean(abs(error))) if n else np.nan,
                mse=mse, rmse=float(np.sqrt(mse)),
                r2=float(1 - np.sum(error ** 2) / sst) if n >= 2 and sst > 0 else np.nan,
                r2_reason='' if n >= 2 and sst > 0 else 'Fewer than two finite pairs or constant actual target')


def classification_row(frame, parameter):
    fields = (*METRICS, 'balanced_accuracy', 'specificity', 'tp', 'tn', 'fp', 'fn',
              'positive_support', 'negative_support', 'precision_macro', 'recall_macro', 'f1_macro',
              'precision_weighted', 'recall_weighted', 'f1_weighted', 'roc_auc', 'average_precision')
    row = dict(parameter=parameter, task='proxy-target nonzero agreement', threshold=.5 if parameter in COUNTS else np.nan,
               n=0, excluded_pairs=len(frame), both_actual_classes=False, reason='', **dict.fromkeys(fields, np.nan))
    if parameter not in COUNTS:
        row['reason'] = 'No validated classification target/threshold; scoring ranges are not ground truth'
        return row, None
    a, scores = pairs(frame, parameter, classification=True)
    actual, predicted = a > 0, scores >= .5
    tn = int(np.sum(~actual & ~predicted)); fp = int(np.sum(~actual & predicted))
    fn = int(np.sum(actual & ~predicted)); tp = int(np.sum(actual & predicted))
    positive, negative = tp + fn, tn + fp
    both = bool(positive and negative)
    row.update(n=len(a), excluded_pairs=len(frame)-len(a), tp=tp, tn=tn, fp=fp, fn=fn,
               positive_support=positive, negative_support=negative, both_actual_classes=both,
               accuracy=divide(tp+tn, len(a)), precision=divide(tp, tp+fp), recall=divide(tp, positive),
               f1=divide(2*tp, 2*tp+fp+fn), specificity=divide(tn, negative))
    if both:
        row['balanced_accuracy'] = (row['recall'] + row['specificity']) / 2
        for name, pos, neg in [('precision', row['precision'], divide(tn, tn+fn)),
                               ('recall', row['recall'], row['specificity']),
                               ('f1', row['f1'], divide(2*tn, 2*tn+fp+fn))]:
            row[name + '_macro'] = (pos + neg) / 2
            row[name + '_weighted'] = (pos*positive + neg*negative) / len(a)
        row['roc_auc'] = float(roc_auc_score(actual, scores))
        row['average_precision'] = float(average_precision_score(actual, scores))
        if not np.isfinite(row['precision_macro']):
            row['reason'] = 'One predicted class absent; undefined precision and class averages are N/A'
    else:
        row['reason'] = 'No finite pairs' if not len(a) else 'Constant actual class; balanced accuracy, class averages, ROC/PR are N/A'
    return row, dict(labels=['zero target', 'nonzero target'], matrix=[[tn, fp], [fn, tp]],
                     orientation='rows actual; columns predicted', threshold=.5, scope=row['task'],
                     n=len(a), both_actual_classes=both)


def compute_tables(predictions):
    regression, classification, comparison, confusion = [], [], [], {}
    groups = list(predictions.groupby('source_dataset', sort=True)) + [('Combined', predictions)]
    for dataset, group in groups:
        confusion[dataset] = {}
        local = []
        for parameter in PARAMETERS:
            for variant in ('predicted', 'raw_predicted'):
                if variant + '_' + parameter in group:
                    regression.append(dict(dataset=dataset, **regression_row(group, parameter, variant)))
            row, matrix = classification_row(group, parameter)
            row = dict(dataset=dataset, **row)
            classification.append(row); local.append(row)
            if matrix is not None:
                confusion[dataset][parameter] = matrix
        summary = dict(dataset=dataset, evaluated_samples=len(group), aggregation='unweighted across valid proxy tasks; heterogeneous meanings')
        # Same contributors for all four summary metrics, avoiding silent denominator changes.
        valid = [r for r in local if r['both_actual_classes'] and all(np.isfinite(r[m]) for m in METRICS)]
        summary.update(included_tasks=';'.join(r['parameter'] for r in valid), task_count=len(valid))
        for metric in METRICS:
            summary[metric] = float(np.mean([r[metric] for r in valid])) if valid else np.nan
        comparison.append(summary)
    return pd.DataFrame(regression), pd.DataFrame(classification), pd.DataFrame(comparison), confusion


def metric_self_test():
    """Known-value unit checks only; these arrays never become evaluation artifacts."""
    test = pd.DataFrame({'actual_wpm':[1.,2.,3.], 'predicted_wpm':[2.,2.,2.]})
    row = regression_row(test, 'wpm', 'predicted')
    assert np.isclose(row['mae'], 2/3) and np.isclose(row['mse'], 2/3)
    assert np.isclose(row['rmse'], np.sqrt(2/3)) and row['r2'] == 0
    test['predicted_wpm'] = [4.,4.,4.]
    assert regression_row(test, 'wpm', 'predicted')['r2'] < 0
    test['actual_wpm'] = [1.,1.,np.nan]
    row = regression_row(test, 'wpm', 'predicted')
    assert np.isnan(row['r2']) and row['n'] == 2 and row['excluded_pairs'] == 1
    test = pd.DataFrame({'actual_filler_count':[0.,0.,1.,1.], 'predicted_filler_count':[0.,.5,.49,1.]})
    row, matrix = classification_row(test,'filler_count')
    assert matrix['matrix'] == [[1,1],[1,1]]
    assert all(np.isclose(row[m], .5) for m in (*METRICS, 'balanced_accuracy', 'specificity', 'f1_macro', 'f1_weighted'))
    test['actual_filler_count'] = 0.
    row,_ = classification_row(test,'filler_count')
    assert np.isnan(row['recall']) and np.isnan(row['balanced_accuracy']) and np.isnan(row['roc_auc'])
    test['predicted_filler_count'] = 0.
    row,_ = classification_row(test,'filler_count')
    assert row['accuracy'] == 1 and np.isnan(row['precision']) and np.isnan(row['f1'])
    row,matrix = classification_row(test,'wpm')
    assert np.isnan(row['accuracy']) and matrix is None
    test['actual_filler_count'] = [0.,1.,np.inf,-1.]
    test['predicted_filler_count'] = [0.,1.,0.,0.]
    row,_ = classification_row(test,'filler_count')
    assert row['n'] == 2 and row['excluded_pairs'] == 2 and row['roc_auc'] == 1
    print('Known-value metric checks passed; no evaluation files generated.')


def save(fig, folder, name):
    fig.savefig(folder / (name + '.png'), dpi=600, bbox_inches='tight', facecolor='white')
    fig.savefig(folder / (name + '.pdf'), bbox_inches='tight', facecolor='white')
    plt.close(fig)


def bars(ax, rows, labels):
    x = np.arange(len(rows)); width = .19
    for i, (metric, color) in enumerate(zip(METRICS, COLORS)):
        values = np.array([r[metric] for r in rows], dtype=float) * 100
        ax.bar(x + (i-1.5)*width, values, width, color=color, label=metric.capitalize())
        for j, value in enumerate(values):
            if np.isfinite(value):
                ax.text(x[j]+(i-1.5)*width, value+1, f'{value:.1f}', ha='center', va='bottom', fontsize=6, rotation=90)
            else:
                ax.text(x[j]+(i-1.5)*width, 2, 'N/A', ha='center', fontsize=6, rotation=90)
    ax.set_xticks(x, labels); ax.set_ylim(0, 100); ax.set_yticks(np.arange(0, 101, 20))
    ax.set_ylabel('Agreement metric (%)'); ax.legend(ncol=4, fontsize=7, loc='upper center', bbox_to_anchor=(.5, 1.15))


def generate_figures(frame, regression, classification, comparison, confusion, folder):
    folder.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':8, 'axes.titlesize':9,
                         'axes.spines.top':False, 'axes.spines.right':False, 'pdf.fonttype':42})
    combined = classification[classification.dataset == 'Combined'].set_index('parameter')
    fig, ax = plt.subplots(figsize=(7.2, 3.8), layout='constrained')
    bars(ax, [combined.loc[p] for p in COUNTS], [LABELS[p] for p in COUNTS])
    fig.suptitle('Proxy-target nonzero agreement (combined validation)\nActual > 0; predicted ≥ 0.5; not event detection', fontsize=10)
    save(fig, folder, 'figure_1_classification_performance')

    # Six independent axes per metric prevent implying compatible units across outputs.
    reg = regression[(regression.dataset == 'Combined') & (regression.prediction_variant == 'predicted')].set_index('parameter')
    fig, axes = plt.subplots(4, 6, figsize=(12, 8), layout='constrained')
    for i, metric in enumerate(('mae', 'mse', 'rmse', 'r2')):
        for j, p in enumerate(PARAMETERS):
            ax = axes[i,j]; value = reg.loc[p, metric]
            if np.isfinite(value):
                ax.bar([0], [value], color=COLORS[i]); ax.axhline(0, color='gray', linewidth=.5)
                ax.text(.5, .9, f'{value:.4g}', ha='center', transform=ax.transAxes, fontsize=8)
            else:
                ax.text(.5, .5, 'N/A', ha='center', transform=ax.transAxes)
            ax.set_xticks([])
            ax.set_title(LABELS[p] if i == 0 else '')
            unit = 'dimensionless' if metric == 'r2' else ('squared target units' if metric == 'mse' else ('words/min' if p == 'wpm' else ('ratio' if p == 'wer' else 'target units')))
            ax.set_ylabel(metric.upper() + '\n' + unit, fontsize=7)
            ax.tick_params(labelsize=7)
    fig.suptitle('Combined regression: original scales; independent axes, no cross-output error average')
    save(fig, folder, 'figure_2_regression_performance')

    for p in PARAMETERS:
        fig, axes = plt.subplots(2,2,figsize=(3.5,3.7),layout='constrained')
        for ax,metric,color in zip(axes.flat,('mae','mse','rmse','r2'),COLORS):
            value = reg.loc[p,metric]
            if np.isfinite(value):
                ax.bar([0],[value],color=color)
                ax.text(.5,.9,f'{value:.5g}',ha='center',transform=ax.transAxes)
            else:
                ax.text(.5,.5,'N/A',ha='center',transform=ax.transAxes)
            ax.set_xticks([]); ax.set_title(metric.upper()); ax.axhline(0,color='gray',linewidth=.5)
            ax.set_ylabel('Dimensionless' if metric == 'r2' else ('Squared target units' if metric == 'mse' else 'Target units'))
        fig.suptitle(LABELS[p] + '\n' + UNITS[p] + '\nFull reconstructed validation diagnostic',fontsize=8)
        save(fig,folder,'regression_single_column_' + p)

    # Include each dataset, preserving constant-class matrices as descriptive counts.
    datasets = list(confusion)
    fig, axes = plt.subplots(len(datasets), 3, figsize=(7.2, 2.2*len(datasets)), squeeze=False, layout='constrained')
    for i, dataset in enumerate(datasets):
        for j, p in enumerate(COUNTS):
            ax = axes[i,j]; matrix = np.asarray(confusion[dataset][p]['matrix'])
            ax.imshow(matrix, cmap='Blues', vmin=0, vmax=max(1, matrix.max()))
            for y in range(2):
                for x in range(2):
                    ax.text(x, y, f'{(("TN", "FP"), ("FN", "TP"))[y][x]}\n{matrix[y,x]}', ha='center', va='center', color='white' if matrix[y,x] > matrix.max()/2 else 'black')
            ax.set_xticks([0,1], ['Zero','Nonzero']); ax.set_yticks([0,1], ['Zero','Nonzero'])
            ax.set_xlabel('Predicted target'); ax.set_ylabel('Actual target'); ax.set_title(dataset + ': ' + LABELS[p])
    fig.suptitle('Proxy-target confusion counts (not event detection ground truth)')
    save(fig, folder, 'figure_3_confusion_matrices')

    fig, ax = plt.subplots(figsize=(7.2, 4), layout='constrained')
    bars(ax, comparison.to_dict('records'), comparison.dataset.tolist())
    fig.suptitle('Descriptive proxy-task macro summaries\nHeterogeneous targets: not an equivalent-task benchmark', fontsize=10)
    save(fig, folder, 'figure_4_dataset_comparison')

    for kind in ('actual_vs_predicted', 'residual_distributions'):
        fig, axes = plt.subplots(2, 3, figsize=(7.2, 5.2), layout='constrained')
        for ax, p in zip(axes.flat, PARAMETERS):
            a,b = pairs(frame,p)
            if len(a):
                if kind == 'actual_vs_predicted':
                    for dataset, group in frame.groupby('source_dataset', sort=True):
                        ga, gb = pairs(group,p)
                        ax.scatter(ga, gb, s=3, alpha=.25, label=dataset, rasterized=True)
                    lo,hi = min(a.min(),b.min()), max(a.max(),b.max())
                    ax.plot([lo,hi],[lo,hi], color='black', linewidth=.7, linestyle='--')
                    ax.set_xlabel('Actual target'); ax.set_ylabel('Predicted target')
                else:
                    ax.hist(b-a, bins='auto', color=COLORS[0], edgecolor='white', linewidth=.3)
                    ax.axvline(0, color='black', linestyle='--', linewidth=.7)
                    ax.set_xlabel('Prediction − actual'); ax.set_ylabel('Samples')
            else:
                ax.text(.5,.5,'N/A: no finite pairs',ha='center',transform=ax.transAxes)
            ax.set_title(LABELS[p] + '\n' + UNITS[p], fontsize=8)
        if kind == 'actual_vs_predicted':
            handles, labels = axes.flat[0].get_legend_handles_labels()
            fig.legend(handles, labels, loc='outside lower center', ncol=3, markerscale=3)
        save(fig, folder, kind)

    fig, axes = plt.subplots(1,3,figsize=(7.2,3.5),layout='constrained')
    dataset_names = list(frame.source_dataset.unique())
    for ax,p in zip(axes,COUNTS):
        zeros, positives = [], []
        for dataset in dataset_names:
            a = pd.to_numeric(frame.loc[frame.source_dataset == dataset, 'actual_'+p], errors='coerce')
            zeros.append(int((a == 0).sum())); positives.append(int(((a > 0) & np.isfinite(a)).sum()))
        ax.bar(dataset_names, zeros, label='Zero', color=COLORS[0]); ax.bar(dataset_names, positives, bottom=zeros, label='Nonzero', color=COLORS[1])
        ax.tick_params(axis='x', rotation=35); ax.set_title(LABELS[p]); ax.set_ylabel('Finite nonnegative labels')
    axes[0].legend(); save(fig,folder,'class_distribution')
    fig,ax = plt.subplots(figsize=(3.5,3),layout='constrained')
    counts = frame.source_dataset.value_counts(sort=False)
    bars_ = ax.bar(counts.index,counts.values,color=COLORS[0]); ax.bar_label(bars_)
    ax.set_ylabel('Evaluated samples'); ax.tick_params(axis='x',rotation=25); ax.margins(y=.15)
    save(fig,folder,'dataset_distribution')

    for name in ('roc_curves', 'precision_recall_curves'):
        fig,axes = plt.subplots(1,3,figsize=(7.2,3),layout='constrained')
        for ax,p in zip(axes,COUNTS):
            plotted = False
            for dataset, group in list(frame.groupby('source_dataset',sort=True)) + [('Combined',frame)]:
                a,scores = pairs(group,p,classification=True); y = a > 0
                if len(np.unique(y)) != 2:
                    continue
                if name == 'roc_curves':
                    x,ycurve,_ = roc_curve(y,scores); metric = roc_auc_score(y,scores)
                    label = f'{dataset} AUC={metric:.3f}'
                else:
                    ycurve,x,_ = precision_recall_curve(y,scores); metric = average_precision_score(y,scores)
                    label = f'{dataset} AP={metric:.3f}'
                ax.plot(x,ycurve,label=label,linewidth=1); plotted=True
            if plotted:
                ax.legend(fontsize=5.5,loc='best')
            else:
                ax.text(.5,.5,'N/A: both classes required',ha='center',transform=ax.transAxes,fontsize=7)
            ax.set(xlim=(0,1),ylim=(0,1.02),title=LABELS[p],xlabel='False positive rate' if name == 'roc_curves' else 'Recall',ylabel='Recall' if name == 'roc_curves' else 'Precision')
        fig.suptitle('Proxy-target nonzero agreement; continuous prediction scores',fontsize=9)
        save(fig,folder,name)


def main(argv=()):
    """Imported main() ignores caller argv; CLI explicitly passes its arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    base = Path(__file__).resolve().parent
    parser.add_argument('--predictions', type=Path, default=base / 'results' / 'predictions.csv')
    parser.add_argument('--output-dir', type=Path, default=base)
    parser.add_argument('--self-test', action='store_true', help='Run known-value metric checks without reading predictions or generating outputs')
    args = parser.parse_args(argv)
    if args.self_test:
        metric_self_test()
        return
    source = args.predictions.resolve()
    content = source.read_bytes()
    frame = pd.read_csv(source, dtype={'sample_id':str, 'source_dataset':str, 'audio_path':str})
    required = {'sample_id','source_dataset','audio_path'} | {prefix+p for prefix in ('actual_','predicted_') for p in PARAMETERS}
    if required - set(frame):
        raise ValueError('Missing prediction columns: ' + ', '.join(sorted(required-set(frame))))
    if frame.empty or frame[['sample_id','source_dataset','audio_path']].isna().any().any():
        raise ValueError('Final predictions must be nonempty and contain identifiers for every row')
    if frame.sample_id.duplicated().any():
        raise ValueError('Duplicate sample_id values; refusing potentially duplicated/resumed inference rows')
    if 'Combined' in set(frame.source_dataset):
        raise ValueError('Combined is reserved for aggregation, not a source dataset name')
    provenance = {'prediction_file':str(source), 'prediction_sha256':hashlib.sha256(content).hexdigest(),
                  'evaluated_csv_rows':len(frame), 'classification_scope':SCOPE}
    for name in ('evaluation_summary.json','audit.json','benchmark.json','environment.json','run_provenance.json'):
        path = source.parent / name
        provenance[name] = compact_evidence(json.loads(path.read_text(encoding='utf-8-sig'))) if path.exists() else {'status':'Unavailable; not independently verified'}
        if path.exists():
            provenance[name]['raw_artifact'] = os.path.relpath(path,args.output_dir/'reports').replace('\\','/')
    summary = provenance['evaluation_summary.json']
    if isinstance(summary,dict):
        if summary.get('smoke_test') or summary.get('complete') is False or summary.get('status') in ('running','incomplete','failed'):
            raise ValueError('Provenance indicates incomplete or smoke-test inference')
        if summary.get('evaluated_samples') is not None and int(summary['evaluated_samples']) != len(frame):
            raise ValueError('Summary evaluated_samples differs from predictions row count')
    if source.read_bytes() != content:
        raise RuntimeError('Predictions changed during read; wait for inference to finish')
    regression,classification,comparison,confusion = compute_tables(frame)
    results = args.output_dir / 'results'; results.mkdir(parents=True,exist_ok=True)
    filtered, excluded, subset_counts = inventory_evidence(source,frame)
    provenance['enriched_prediction_sha256'] = hashlib.sha256(source.read_bytes()).hexdigest()
    provenance['subset_counts'] = subset_counts.to_dict('records')
    provenance['evaluation_scope'] = 'Full reconstructed validation is leakage-affected diagnostic evidence, not clean heldout evaluation. Hash-filtered supplement does not remove speaker/recording overlap or prove historical membership.'
    excluded.to_csv(results/'leakage_excluded_samples.csv',index=False)
    subset_counts.to_csv(results/'subset_counts.csv',index=False)
    for data in (regression,classification,comparison):
        data['evaluation_scope'] = 'full_reconstructed_validation_diagnostic'
    filtered_reg,filtered_cls,filtered_comparison,filtered_confusion = compute_tables(filtered)
    for name,data in [('regression_metrics',filtered_reg),('classification_metrics',filtered_cls),('dataset_wise_metrics',filtered_comparison)]:
        data['evaluation_scope'] = 'file_hash_leakage_filtered_supplement_not_independent_test'
        data.to_csv(results/('leakage_filtered_'+name+'.csv'),index=False,na_rep='N/A')
    (results/'leakage_filtered_confusion_matrices.json').write_text(json.dumps(filtered_confusion,indent=2,allow_nan=False),encoding='utf-8')
    for name, data in [('regression_metrics',regression),('classification_metrics',classification),('dataset_wise_metrics',comparison)]:
        data.to_csv(results / (name+'.csv'),index=False,na_rep='N/A')
    (results/'confusion_matrices.json').write_text(json.dumps(confusion,indent=2,allow_nan=False),encoding='utf-8')
    (results/'report_provenance.json').write_text(json.dumps(provenance,indent=2,ensure_ascii=False),encoding='utf-8')
    gt = ground_truth(sorted(frame.source_dataset.unique()))
    gt.to_csv(results/'ground_truth_analysis.csv',index=False)
    generate_figures(frame,regression,classification,comparison,confusion,args.output_dir/'figures')
    write_reports(args.output_dir/'reports',frame,regression,classification,comparison,provenance,gt,
                  supplement=(filtered_reg,filtered_cls,filtered_comparison,subset_counts))
    print(f'Generated full diagnostic and leakage-filtered metrics, 16 PNG/PDF figure pairs and four reports from {len(frame)} real inference rows in {args.output_dir.resolve()}')


if __name__ == '__main__':
    main(sys.argv[1:])
