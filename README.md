## [CVPR 2026] Dropping Anchor and Spherical Harmonics for Sparse-view Gaussian Splatting

[Original project and visual comparisons](https://sk-fun.top/DropAnSH-GS/) · [CVPR paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fang_Dropping_Anchor_and_Spherical_Harmonics_for_Sparse-view_Gaussian_Splatting_CVPR_2026_paper.html) · [Open manuscript](https://arxiv.org/abs/2602.20933) · [Supplement](https://openaccess.thecvf.com/content/CVPR2026/supplemental/Fang_Dropping_Anchor_and_CVPR_2026_supplemental.pdf)

### Reproducing the sparse-view experiments

Start with the [LLFF reproduction guide](https://sk-fun.top/DropAnSH-GS_Awesome/reproduce/). It documents the training settings in Section 4.1, a reference camera split, the evaluation steps and scores from Table 1.

- [Prepare a comparison split and check RGB PSNR](reproduction/llff_check.py) using the listed registered camera names and held-out renders.
- [Download the LLFF reference results](reproduction/llff-reference.json) for 3, 6 and 9 input views.
- See the [DropGaussian baseline implementation](https://github.com/DCVL-3D/DropGaussian_release) for the independent-splat dropout comparison.

From the repository root, prepare a list of registered image filenames for one scene, one filename per line. To score your own renders, provide two directories containing matching 8-bit RGB PNGs for every held-out camera, named by camera stem.

```sh
python3 reproduction/llff_check.py split cameras.txt --views 3 > split.json
python3 -m pip install Pillow
python3 reproduction/llff_check.py score split.json renders/ reference/
```

Section 4.1 reports 10,000 iterations on one H100. The anchor rate ramps from 0 to 0.02 with ten neighbors, and the SH dropout probability is 0.2. The authors average stochastic methods over three runs. On three-view LLFF, Table 1 reports 20.68 dB PSNR for DropAnSH-GS, 20.33 dB for DropGaussian, and 19.17 dB for 3DGS. The score command measures one scene and run at a time.

The split utility implements the public baseline’s camera-selection rule. The exact per-scene manifests, checkpoints and full training implementation from the DropAnSH-GS experiments are not included in this release.

#### Updates
- [x] Publish experiment settings, comparison split utility and benchmark reference results
- [ ] Release training code
