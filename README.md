## [CVPR 2026] Dropping Anchor and Spherical Harmonics for Sparse-view Gaussian Splatting

[Original project and visual comparisons](https://sk-fun.top/DropAnSH-GS/) · [CVPR paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fang_Dropping_Anchor_and_Spherical_Harmonics_for_Sparse-view_Gaussian_Splatting_CVPR_2026_paper.html) · [Open manuscript](https://arxiv.org/abs/2602.20933) · [Supplement](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Fang_Dropping_Anchor_and_CVPR_2026_supplemental.pdf)

### Reproducing the sparse-view experiments

Start with the [LLFF reproduction guide](https://sk-fun.top/DropAnSH-GS_Awesome/reproduce/). It documents the training settings in Section 4.1, a reference camera split, the evaluation steps and scores from Table 1.

- [Prepare a comparison split and check RGB PSNR](https://sk-fun.top/DropAnSH-GS_Awesome/reproduce/llff_check.py) using the listed registered camera names and held-out renders.
- [Download the LLFF reference results](https://sk-fun.top/DropAnSH-GS_Awesome/reproduce/llff-reference.json) for 3, 6 and 9 input views.
- See the [DropGaussian baseline implementation](https://github.com/DCVL-3D/DropGaussian_release) for the independent-splat dropout comparison.

The split utility implements the public baseline’s camera-selection rule. The exact per-scene manifests, checkpoints and full training implementation from the DropAnSH-GS experiments are not included in this release.

#### Updates
- [x] Publish experiment settings, comparison split utility and benchmark reference results
- [ ] Release training code
