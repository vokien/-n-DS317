# Tổng hợp 18 Study Optuna TPE (30/30 trials, Val_ES seed 42)

| Model | Fold | Trials COMPLETE | Val_ES Macro MAE (h) | Best Iter / Epoch | Best Params |
|---|---|---:|---:|---:|---|
| bilstm | f1 | 30/30 | 18.2306 | 1 | `{"dropout": 0.04247892089461692, "lr": 0.00021323136621536126, "weight_decay": 0.0015897239999728811, "batch_size": 256, "hidden_dim": 128, "num_layers": 2}` |
| bilstm | f2 | 30/30 | 17.2719 | 1 | `{"dropout": 0.18205687850912056, "lr": 0.00035996030565227534, "weight_decay": 5.509613605554777e-06, "batch_size": 1024, "hidden_dim": 96, "num_layers": 1}` |
| bilstm | f3 | 30/30 | 15.8047 | 1 | `{"dropout": 0.3169352847313271, "lr": 0.00287233616974646, "weight_decay": 0.00823447301734316, "batch_size": 1024, "hidden_dim": 96, "num_layers": 2}` |
| cat | f1 | 30/30 | 18.4503 | 29 | `{"learning_rate": 0.07051045462951425, "depth": 8, "l2_leaf_reg": 3.123368457102633, "random_strength": 2.1811178683191828, "subsample": 0.8962044143213691}` |
| cat | f2 | 30/30 | 15.6896 | 74 | `{"learning_rate": 0.025530783834027772, "depth": 8, "l2_leaf_reg": 4.368789986555337, "random_strength": 3.2449978510002158, "subsample": 0.832059417166787}` |
| cat | f3 | 30/30 | 15.1915 | 9 | `{"learning_rate": 0.14946371222771235, "depth": 8, "l2_leaf_reg": 0.8498541292951697, "random_strength": 0.10670649237194867, "subsample": 0.8164514481212168}` |
| lgb | f1 | 30/30 | 18.3256 | 25 | `{"learning_rate": 0.06900010478216378, "num_leaves": 60, "max_depth": 12, "min_child_samples": 68, "subsample": 0.9420958892124962, "colsample_bytree": 0.9180359565765452, "reg_alpha": 0.00016228302648150331, "reg_lambda": 5.84795075921094}` |
| lgb | f2 | 30/30 | 15.7913 | 21 | `{"learning_rate": 0.07962023031268131, "num_leaves": 113, "max_depth": 6, "min_child_samples": 61, "subsample": 0.8677867804628537, "colsample_bytree": 0.9795454477652206, "reg_alpha": 0.15065563551970718, "reg_lambda": 4.563791110144614}` |
| lgb | f3 | 30/30 | 14.4985 | 46 | `{"learning_rate": 0.03847235044964932, "num_leaves": 116, "max_depth": 10, "min_child_samples": 41, "subsample": 0.8574704058964918, "colsample_bytree": 0.8273912086744483, "reg_alpha": 0.0003223511416720459, "reg_lambda": 5.559683940935599}` |
| patchtst | f1 | 30/30 | 18.9403 | 1 | `{"dropout": 0.017989233821119888, "lr": 0.0005455589929622178, "weight_decay": 0.000507544284525717, "batch_size": 1024, "d_model": 64, "nhead": 2, "patch_len": 2, "num_layers": 2}` |
| patchtst | f2 | 30/30 | 16.7381 | 1 | `{"dropout": 0.017989233821119888, "lr": 0.0006400109211569544, "weight_decay": 0.00013562781997254137, "batch_size": 1024, "d_model": 64, "nhead": 2, "patch_len": 2, "num_layers": 2}` |
| patchtst | f3 | 30/30 | 16.2946 | 4 | `{"dropout": 0.25473842508478906, "lr": 0.0009812638666786783, "weight_decay": 0.00038721920791014207, "batch_size": 512, "d_model": 32, "nhead": 2, "patch_len": 6, "num_layers": 1}` |
| stgnn | f1 | 30/30 | 17.9267 | 1 | `{"dropout": 0.24844577126495784, "lr": 0.0006284940350168388, "weight_decay": 0.002356131696972629, "batch_size": 256, "hidden_dim": 96}` |
| stgnn | f2 | 30/30 | 17.3063 | 3 | `{"dropout": 0.3073533239563479, "lr": 0.0004458830665669579, "weight_decay": 5.122127441561044e-06, "batch_size": 1024, "hidden_dim": 128}` |
| stgnn | f3 | 30/30 | 16.6566 | 4 | `{"dropout": 0.2053548677550634, "lr": 0.0005978280850231049, "weight_decay": 1.3631409561903411e-05, "batch_size": 512, "hidden_dim": 64}` |
| tft | f1 | 30/30 | 19.4516 | 8 | `{"dropout": 0.19637402181135977, "lr": 0.0008550019889652077, "weight_decay": 0.0003490334442886119, "batch_size": 1024, "hidden_dim": 32, "nhead": 4}` |
| tft | f2 | 30/30 | 17.6178 | 5 | `{"dropout": 0.3284086318699454, "lr": 0.00022593871549481643, "weight_decay": 1.596235580063316e-06, "batch_size": 1024, "hidden_dim": 96, "nhead": 2}` |
| tft | f3 | 30/30 | 15.7993 | 3 | `{"dropout": 0.19087159012836707, "lr": 0.0014502187561893788, "weight_decay": 0.00015627327709199644, "batch_size": 1024, "hidden_dim": 96, "nhead": 4}` |
