# mistral-5-flash-free-desktop

Desktop client and Python CLI router for **Mistral 5 Flash** (`422B` total / `24B` active sparse Mixture-of-Experts, `1M`-token multimodal context, jointly pre-trained with NVIDIA through the Nemotron Coalition on DSX) alongside its single-GPU sibling **Mistral 5 Nano** (`95B` total / `6.7B` active).

<p align="center">
<img width="1672" height="941" alt="images1" src="https://github.com/user-attachments/assets/f8969a2c-f8d5-4819-892c-5757476f9b01" />
<img width="2400" height="1582" alt="images2" src="https://github.com/user-attachments/assets/5ce8e081-3a68-4d54-8ffd-0ed7f76c93c6" />
<img width="1280" height="720" alt="images3" src="https://github.com/user-attachments/assets/3e711ee2-fb78-409d-9007-40e2ba8a87b0" />


## Mistral 5 Flash 422B MoE and 1M Context Budget
- **Flash vs Nano tier routing**: chooses between `mistral-5-flash` (`422B/24B`) for deep coding agents and `mistral-5-nano` (`95B/6.7B`) for single-GPU local inference via [`moe_router.py`](files/mistral5_desk/moe_router.py).
- **1M multimodal window planner**: accounts for text tokens and image patches cleanly inside [`context_1m.py`](files/mistral5_desk/context_1m.py).

<p align="center">
<img width="704" height="435" alt="images4" src="https://github.com/user-attachments/assets/383e9ce6-b511-41c2-8eb3-8ce7f3959a89" />


## Le Chat, OpenRouter, and Ollama Failover
1. Bridges Le Chat API profiles, OpenRouter endpoints, and local Ollama (`127.0.0.1:11434`) through [`nemotron_bridge.py`](files/mistral5_desk/nemotron_bridge.py).
2. Run diagnostics via `python -m mistral5_desk.cli status --tier flash`.
<img width="1280" height="720" alt="images5" src="https://github.com/user-attachments/assets/dc1ea81f-a648-49b5-90a3-ddf203385e34" />
