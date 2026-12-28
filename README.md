<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:000000,100:1a1a1a&height=200&section=header&text=awesome-medical-ai&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=A%20curated%20list%20of%20medical%20AI%20resources&descAlignY=58&descSize=16" alt="awesome-medical-ai header" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=18&duration=3000&pause=1000&color=C0C0C0&center=true&vCenter=true&width=720&lines=Medical+imaging+datasets+%26+frameworks;Segmentation+%C2%B7+Classification+%C2%B7+Detection;MONAI+%C2%B7+DICOM+%C2%B7+NIfTI+%C2%B7+MLOps" alt="Typing SVG" />

[![Awesome](https://img.shields.io/badge/Awesome-curated-000000?style=for-the-badge&logo=awesomelists&logoColor=white)](https://github.com/sindresorhus/awesome)
[![License: MIT](https://img.shields.io/badge/License-MIT-333333?style=for-the-badge)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-555555?style=for-the-badge)](CONTRIBUTING.md)
[![CI](https://img.shields.io/badge/CI-link--check-1a1a1a?style=for-the-badge&logo=githubactions&logoColor=white)](.github/workflows/ci.yml)

</div>

A curated list of medical AI resources: imaging datasets, segmentation and classification frameworks, DICOM/NIfTI tooling, the MONAI ecosystem, medical LLMs, benchmarks, tutorials, deployment tools, and journals/communities. Every GitHub link was verified to resolve to a real repository at curation time; dataset and journal links point to canonical project pages. Always check a resource's own license, data-use terms, and current status before using it.

> **Scope & disclaimer:** This is a curated index for research and education, not an endorsement of any listed project and not medical advice. Inclusion does not imply clinical validation, regulatory clearance, or fitness for diagnosis or treatment. Medical AI systems require proper validation, ethics review, and regulatory approval before any clinical use.

## Contents

- [Datasets](#datasets)
- [Segmentation Frameworks](#segmentation-frameworks)
- [Classification and Detection Frameworks](#classification-and-detection-frameworks)
- [Medical Imaging Libraries and Tools](#medical-imaging-libraries-and-tools)
- [MONAI Ecosystem](#monai-ecosystem)
- [Medical LLMs and Multimodal Models](#medical-llms-and-multimodal-models)
- [Papers Benchmarks and Challenges](#papers-benchmarks-and-challenges)
- [Tutorials and Courses](#tutorials-and-courses)
- [MLOps and Deployment](#mlops-and-deployment)
- [Journals and Communities](#journals-and-communities)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Datasets

- [ADNI](https://adni.loni.usc.edu/) — Alzheimer's Disease Neuroimaging Initiative; longitudinal MRI/PET and clinical data under a data-use agreement.
- [BraTS](https://www.med.upenn.edu/cbica/brats2020/data.html) — Multimodal brain MRI with expert glioma segmentations from the Brain Tumor Segmentation challenge series.
- [CheXpert](https://stanfordmlgroup.github.io/competitions/chexpert/) — Large chest radiograph dataset from Stanford with uncertainty-aware pathology labels.
- [EchoNet-Dynamic](https://echonet.github.io/dynamic/) — Echocardiogram videos with expert tracings for ejection-fraction estimation research.
- [ISIC Archive](https://www.isic-archive.com/) — International Skin Imaging Collaboration archive of dermoscopic skin-lesion images.
- [KiTS19](https://github.com/neheller/kits19) — Official repository of the 2019 Kidney and Kidney Tumor Segmentation Challenge.
- [LUNA16](https://luna16.grand-challenge.org/) — Lung nodule analysis challenge on chest CT, built on the LIDC-IDRI annotations.
- [Medical Datasets (adalca)](https://github.com/adalca/medical-datasets) — Community-maintained tracking list of medical, mostly imaging, datasets.
- [Medical Segmentation Decathlon](http://medicaldecathlon.com/) — Ten diverse 3D segmentation tasks (brain, liver, lung, heart, and more) with a shared benchmark.
- [MedMNIST](https://github.com/MedMNIST/MedMNIST) — Standardized 2D and 3D biomedical image classification datasets in a lightweight format.
- [MIMIC Code Repository](https://github.com/MIT-LCP/mimic-code) — Community code for the MIMIC family of critical-care databases hosted on PhysioNet.
- [NIH ChestX-ray14](https://nihcc.app.box.com/v/ChestXray-NIHCC) — NIH Clinical Center chest X-rays with NLP-mined disease labels.
- [OpenNeuro](https://openneuro.org/) — Open platform for sharing neuroimaging datasets in BIDS format.
- [PhysioNet](https://physionet.org/) — Repository of biomedical signal, waveform, and clinical databases, including credentialed datasets.
- [The Cancer Imaging Archive (TCIA)](https://www.cancerimagingarchive.net/) — Large public archive of cancer medical images linked to clinical and genomic data.

## Segmentation Frameworks

- [3D U-Net (pytorch-3dunet)](https://github.com/wolny/pytorch-3dunet) — PyTorch implementation of 3D U-Net for volumetric semantic segmentation.
- [Brain Segmentation PyTorch](https://github.com/mateuszbuda/brain-segmentation-pytorch) — U-Net implementation for FLAIR abnormality segmentation in brain MRI.
- [MedNeXt](https://github.com/MIC-DKFZ/MedNeXt) — Fully ConvNeXt architecture for 3D medical image segmentation (MICCAI 2023).
- [MedSAM](https://github.com/bowang-lab/MedSAM) — Segment Anything adapted and fine-tuned for medical images.
- [nnU-Net](https://github.com/MIC-DKFZ/nnUNet) — Self-configuring framework for medical image segmentation that adapts preprocessing, architecture, and training to a dataset.
- [Segment Anything (SAM)](https://github.com/facebookresearch/segment-anything) — Meta's promptable foundation model for image segmentation, widely adapted in medical imaging.
- [Segment Anything 2 (SAM 2)](https://github.com/facebookresearch/sam2) — Meta's successor model for promptable segmentation in images and video.
- [segmentation_models.pytorch](https://github.com/qubvel-org/segmentation_models.pytorch) — Segmentation models with many pretrained convolutional and transformer backbones.
- [TotalSegmentator](https://github.com/wasserth/TotalSegmentator) — Tool for robust segmentation of many anatomical structures in CT and MR images.
- [TransUNet](https://github.com/Beckschen/TransUNet) — Official project for TransUNet, combining transformers with U-Net for medical segmentation.

## Classification and Detection Frameworks

- [Detectron2](https://github.com/facebookresearch/detectron2) — Meta platform for object detection, segmentation, and other visual recognition tasks.
- [fastai](https://github.com/fastai/fastai) — High-level deep learning library often used for rapid medical imaging baselines.
- [Keras](https://github.com/keras-team/keras) — High-level deep learning API with a large ecosystem of imaging examples.
- [Medical Detection Toolkit](https://github.com/MIC-DKFZ/medicaldetectiontoolkit) — 2D and 3D object detectors (Mask R-CNN, RetinaNet, Retina U-Net) tailored to medical images.
- [MMDetection](https://github.com/open-mmlab/mmdetection) — OpenMMLab detection toolbox and benchmark with many detector implementations.
- [PyTorch](https://github.com/pytorch/pytorch) — The deep learning framework underlying most medical imaging research code.
- [PyTorch Image Models (timm)](https://github.com/huggingface/pytorch-image-models) — Large collection of pretrained image encoders/backbones with training and export scripts.
- [reproduce-chexnet](https://github.com/jrzech/reproduce-chexnet) — Community reproduction study of the CheXNet chest X-ray classifier.
- [TensorFlow](https://github.com/tensorflow/tensorflow) — Deep learning framework with medical imaging examples and deployment tooling.
- [TorchXRayVision](https://github.com/mlmed/torchxrayvision) — Library of chest X-ray datasets and pretrained models for classification and segmentation.
- [Ultralytics](https://github.com/ultralytics/ultralytics) — YOLO family for detection, instance/semantic segmentation, and classification.

## Medical Imaging Libraries and Tools

- [3D Slicer](https://github.com/Slicer/Slicer) — Free multi-platform software for medical image visualization and computing.
- [Albumentations](https://github.com/albumentations-team/albumentations) — Fast image augmentation library widely used in medical imaging pipelines.
- [ANTs](https://github.com/ANTsX/ANTs) — Advanced Normalization Tools for image registration and segmentation.
- [batchgenerators](https://github.com/MIC-DKFZ/batchgenerators) — Data augmentation framework for 2D and 3D classification and segmentation.
- [Cornerstone3D](https://github.com/cornerstonejs/cornerstone3D) — JavaScript libraries for building web-based medical imaging applications.
- [dcm4che](https://github.com/dcm4che/dcm4che) — DICOM implementation and toolkit in Java.
- [dicomweb-client](https://github.com/ImagingDataCommons/dicomweb-client) — Python client for DICOMweb RESTful services.
- [fo-dicom](https://github.com/fo-dicom/fo-dicom) — Fellow Oak DICOM library for .NET.
- [highdicom](https://github.com/ImagingDataCommons/highdicom) — High-level DICOM abstractions for Python, including segmentation and structured reports.
- [IDC Index](https://github.com/ImagingDataCommons/idc-index) — Python package simplifying access to data in the NCI Imaging Data Commons.
- [ITK](https://github.com/InsightSoftwareConsortium/ITK) — Insight Toolkit for image processing, segmentation, and registration in 2D/3D and beyond.
- [MRtrix3](https://github.com/MRtrix3/mrtrix3) — Tools for advanced diffusion MRI analysis and tractography.
- [NiBabel](https://github.com/nipy/nibabel) — Python package for neuroimaging file formats including NIfTI.
- [OHIF Viewers](https://github.com/OHIF/Viewers) — Zero-footprint web DICOM viewer and lesion tracker.
- [OpenCV](https://github.com/opencv/opencv) — General computer vision library used for preprocessing and classical image analysis.
- [pydicom](https://github.com/pydicom/pydicom) — Read, modify, and write DICOM files in Python.
- [pynetdicom](https://github.com/pydicom/pynetdicom) — Python implementation of the DICOM networking protocol.
- [scikit-image](https://github.com/scikit-image/scikit-image) — Image processing algorithms in Python.
- [SimpleITK](https://github.com/SimpleITK/SimpleITK) — Simplified layer over ITK for rapid prototyping and education.
- [TorchIO](https://github.com/TorchIO-project/torchio) — Medical imaging preprocessing, augmentation, and patch sampling for deep learning.

## MONAI Ecosystem

- [Clara Train Examples](https://github.com/NVIDIA/clara-train-examples) — Example notebooks for building medical imaging deep learning models with NVIDIA Clara Train.
- [MONAI](https://github.com/Project-MONAI/MONAI) — PyTorch-based AI toolkit for healthcare imaging: transforms, networks, losses, and workflows.
- [MONAI Deploy](https://github.com/Project-MONAI/monai-deploy) — Framework for developing, packaging, and running medical AI applications in clinical production settings.
- [MONAI Deploy App SDK](https://github.com/Project-MONAI/monai-deploy-app-sdk) — SDK to design, develop, and verify AI applications for healthcare imaging.
- [MONAI Label](https://github.com/Project-MONAI/MONAILabel) — Intelligent open-source image labeling and active-learning tool.
- [MONAI Model Zoo](https://github.com/Project-MONAI/model-zoo) — Pretrained models hosted in the MONAI Bundle format.
- [MONAI Research Contributions](https://github.com/Project-MONAI/research-contributions) — Implementations of recent research prototypes and demonstrations using MONAI.
- [MONAI Tutorials](https://github.com/Project-MONAI/tutorials) — Official MONAI tutorials and example workflows.

## Medical LLMs and Multimodal Models

- [BioBERT](https://github.com/dmis-lab/biobert) — Pretrained biomedical language representation model for text mining.
- [BioGPT](https://github.com/microsoft/BioGPT) — Microsoft's generative pretrained transformer for biomedical text.
- [BioMistral](https://github.com/BioMistral/BioMistral) — Open medical LLM suite built on Mistral.
- [HuatuoGPT](https://github.com/FreedomIntelligence/HuatuoGPT) — Open medical GPT project aimed at doctor-like dialogue.
- [LLaVA-Med](https://github.com/microsoft/LLaVA-Med) — Large language-and-vision assistant for biomedicine.
- [Meditron](https://github.com/epfLLM/meditron) — Suite of open-source medical large language models from EPFL.
- [PMC-LLaMA](https://github.com/chaoyi-wu/PMC-LLaMA) — Open-source language models for medicine trained on biomedical literature.
- [Transformers](https://github.com/huggingface/transformers) — Hugging Face model-definition framework for text, vision, and multimodal models.

## Papers Benchmarks and Challenges

- [arXiv](https://arxiv.org/) — Preprint server; medical imaging work appears under eess.IV, cs.CV, and cs.LG.
- [Grand Challenge](https://grand-challenge.org/) — Platform hosting biomedical imaging challenges, algorithms, and archives.
- [Kaggle](https://www.kaggle.com/) — Competitions platform that regularly hosts medical imaging challenges.
- [MedicalNet](https://github.com/Tencent/MedicalNet) — 3D-ResNet pretrained models and code for medical image analysis transfer learning.
- [MedPerf](https://github.com/mlcommons/medperf) — MLCommons open benchmarking platform for medical AI using federated evaluation.
- [MICCAI](https://miccai.org/) — International conference and society for medical image computing and computer-assisted intervention.
- [Papers With Code](https://paperswithcode.com/) — Papers linked to code and benchmark leaderboards, including medical tasks.

## Tutorials and Courses

- [CS231n](https://cs231n.stanford.edu/) — Stanford course on convolutional neural networks for visual recognition.
- [DSB2017 Solution (grt123)](https://github.com/lfz/DSB2017) — Winning-team solution code from the 2017 Data Science Bowl lung cancer challenge.
- [Hugging Face](https://huggingface.co/) — Model/dataset hub and courses covering vision, NLP, and multimodal models.
- [Kaggle Learn](https://www.kaggle.com/learn) — Free micro-courses on machine learning, deep learning, and computer vision.
- [Practical Deep Learning for Coders](https://course.fast.ai/) — fast.ai's hands-on deep learning course.
- [scikit-learn](https://github.com/scikit-learn/scikit-learn) — Machine learning in Python, with extensive documentation and examples for classical baselines.

## MLOps and Deployment

- [Apache Airflow](https://github.com/apache/airflow) — Workflow orchestration platform for data and ML pipelines.
- [BentoML](https://github.com/bentoml/BentoML) — Framework for serving AI models and building inference APIs.
- [ClearML](https://github.com/clearml/clearml) — Experiment management, orchestration, and serving for ML workflows.
- [DVC](https://github.com/treeverse/dvc) — Data versioning and ML experiment tracking on top of Git.
- [Evidently](https://github.com/evidentlyai/evidently) — ML and LLM observability: evaluation, testing, and monitoring.
- [Gradio](https://github.com/gradio-app/gradio) — Build and share ML demo apps in Python.
- [Hugging Face Datasets](https://github.com/huggingface/datasets) — Library and hub for ready-to-use datasets.
- [Kubeflow](https://github.com/kubeflow/kubeflow) — Cloud-native AI platform on Kubernetes.
- [MLflow](https://github.com/mlflow/mlflow) — Experiment tracking, model registry, and deployment platform.
- [NVFlare](https://github.com/NVIDIA/NVFlare) — NVIDIA federated learning runtime, relevant to multi-site medical training.
- [ONNX](https://github.com/onnx/onnx) — Open standard for machine learning model interoperability.
- [OpenVINO](https://github.com/openvinotoolkit/openvino) — Toolkit for optimizing and deploying AI inference, including on CPU/edge.
- [Prefect](https://github.com/PrefectHQ/prefect) — Workflow orchestration framework for data pipelines.
- [Ray](https://github.com/ray-project/ray) — Distributed AI compute engine for training and serving.
- [Streamlit](https://github.com/streamlit/streamlit) — Framework for data apps and dashboards in Python.
- [TensorRT](https://github.com/NVIDIA/TensorRT) — NVIDIA SDK for high-performance deep learning inference on GPUs.
- [Triton Inference Server](https://github.com/triton-inference-server/server) — Optimized inference server for cloud and edge deployment.
- [Weights & Biases](https://github.com/wandb/wandb) — Experiment tracking and model management platform.

## Journals and Communities

- [IEEE Transactions on Medical Imaging](https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=42) — IEEE journal for medical imaging methodology.
- [Lancet Digital Health](https://www.thelancet.com/journals/landig/home) — Clinical digital-health research journal.
- [Medical Image Analysis](https://www.sciencedirect.com/journal/medical-image-analysis) — Elsevier journal for medical and biomedical image analysis.
- [Nature Medicine](https://www.nature.com/nm/) — Biomedical research journal that publishes major clinical AI studies.
- [npj Digital Medicine](https://www.nature.com/npjdigitalmed/) — Open-access digital medicine journal.
- [Radiology: Artificial Intelligence](https://pubs.rsna.org/journal/ai) — RSNA journal on AI applications in imaging.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first: one resource per pull request, alphabetical order within a category, a one-line honest description, and a link that resolves. Self-promotional or unverifiable entries will not be merged. A local offline link/format checker lives in `tools/check_links.py` and runs in CI.

## Author

Curated by **Osameh Zabihizadeh** — Software Engineer at Vision Vanguard, based in Qeshm, Iran, working on AI/machine learning, computer vision, and medical image processing.

- GitHub: [@OsamehCode](https://github.com/OsamehCode)
- LinkedIn: [osameh-zabihizadeh](https://www.linkedin.com/in/osameh-zabihizadeh)

## License

This list is released under the [MIT License](LICENSE). Listed projects and datasets keep their own licenses and data-use terms — check each one before use.

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1a1a,100:000000&height=120&section=footer" alt="footer" />

</div>
