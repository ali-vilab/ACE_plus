from . import modules


NODE_CLASS_MAPPINGS = {
    "FluxMRACEPlus": modules.FluxMRACEPlus,
    "FluxMRModiACEPlus": modules.FluxMRModiACEPlus,
    "ACEPlusDataset": modules.ACEPlusDataset,
    "LatentDiffusionACEPlus": modules.LatentDiffusionACEPlus,
    "FormalACEPlusSolver": modules.FormalACEPlusSolver,
    "ACEHFEmbedder": modules.ACEHFEmbedder,
    "T5ACEPlusClipFluxEmbedder": modules.T5ACEPlusClipFluxEmbedder,
    "ACECheckpointHook": modules.ACECheckpointHook,
    "ACEBackwardHook": modules.ACEBackwardHook,
}


NODE_DISPLAY_NAME_MAPPINGS = {
    "FluxMRACEPlus": "Flux MR ACE Plus",
    "FluxMRModiACEPlus": "Flux MR Modi ACE Plus",
    "ACEPlusDataset": "ACE Plus Dataset",
    "LatentDiffusionACEPlus": "Latent Diffusion ACE Plus",
    "FormalACEPlusSolver": "Formal ACE Plus Solver",
    "ACEHFEmbedder": "ACE HuggingFace Embedder",
    "T5ACEPlusClipFluxEmbedder": "T5 ACE Plus CLIP Flux Embedder",
    "ACECheckpointHook": "ACE Checkpoint Hook",
    "ACEBackwardHook": "ACE Backward Hook",
}
