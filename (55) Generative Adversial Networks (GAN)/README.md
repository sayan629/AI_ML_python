<div align="center">

<img src="https://capsule-render.vercel.app/api?type=venom&color=0:0ea5e9,50:a855f7,100:f43f5e&height=300&section=header&text=GANs&fontSize=96&fontColor=ffffff&animation=twinkling&fontAlignY=36&desc=Deep%20Learning%20Part%2011&descSize=28&descAlignY=62&stroke=ffffff&strokeWidth=1" alt="GAN banner" width="100%"/>

<a href="https://git.io/typing-svg">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&duration=3000&pause=900&color=A855F7&center=true&vCenter=true&width=780&height=50&lines=Generative+Adversarial+Networks;The+Thief+vs+the+Police+%F0%9F%95%B5%EF%B8%8F;Generator+%E2%80%A2+Discriminator+%E2%80%A2+Training;Train+a+GAN+on+CelebA+Faces" alt="Typing SVG" />
</a>

<br/>

<img src="https://img.shields.io/badge/Deep%20Learning-Part%2011-a855f7?style=for-the-badge"/>
<img src="https://img.shields.io/badge/GAN-Generative%20AI-f43f5e?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Dataset-CelebA-0ea5e9?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
<img src="https://img.shields.io/badge/Google%20Colab-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white"/>

</div>

<br/>

> [!NOTE]
> A **GAN** is a neural network setup that **generates fake data which looks like real data**. These notes walk through the idea, the two networks, their loss functions, and a **vanilla GAN trained on the CelebA face dataset**, including real output after the first epochs.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧭 Table of Contents

<div align="center">

| | | |
|:---:|:---:|:---:|
| **🎭 01**<br/>[Introduction to GANs](#-1-introduction-to-gans) | **🧩 02**<br/>[GAN Architecture](#-2-gan-architecture) | **🎨 03**<br/>[Generator Network](#-3-generator-network) |
| **📂 04**<br/>[Setting Up CelebA](#-4-setting-up-the-celeba-dataset) | **🔧 05**<br/>[Generator Implementation](#-5-generator-implementation) | **🔍 06**<br/>[Discriminator Network](#-6-discriminator-network) |
| **🔨 07**<br/>[Discriminator Implementation](#-7-discriminator-implementation) | **🔥 08**<br/>[Training the GAN](#-8-training-the-gan) | **🌄 09**<br/>[Generated Fake Images](#-9-generated-fake-images) |
| **📈 10**<br/>[Output After Epoch 1 and 2](#-10-output-after-the-1st-and-2nd-epoch) | **🚑 11**<br/>[Common Problems and Fixes](#-11-common-problems-and-fixes) | **💡 12**<br/>[Tips for Better Results](#-12-tips-for-better-results) |
| **📏 13**<br/>[How to Evaluate a GAN](#-13-how-to-evaluate-a-gan) | **🧱 14**<br/>[Next Step: DCGAN Code](#-14-next-step-dcgan-code) | **🌍 15**<br/>[Variants and Applications](#-15-gan-variants-and-applications) |
| **🤝 16**<br/>[Responsible Use](#-16-responsible-use) | **📖 17**<br/>[Glossary and FAQ](#-17-glossary-and-faq) | **🔗 18**<br/>[Further Reading](#-18-further-reading) |
| **🆚 +**<br/>[DCGAN vs Vanilla GAN](#-dcgan-vs-vanilla-gan) | **🗺️ +**<br/>[Quick Summary](#-quick-summary) | |

</div>

### 🧭 Methodology at a glance

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#a855f7','lineColor':'#a855f7','fontSize':'15px'}}}%%
flowchart LR
    A["📂 1. Prepare<br/>CelebA data"] --> B["🎨 2. Build<br/>Generator"]
    B --> C["🔍 3. Build<br/>Discriminator"]
    C --> D["⚖️ 4. Define<br/>losses (BCE)"]
    D --> E["🔥 5. Train<br/>G and D in turns"]
    E --> F["🌄 6. Show fake<br/>images each epoch"]
    F --> G(["📈 7. Inspect<br/>losses and output"])
    style A fill:#fde68a,stroke:#f59e0b
    style E fill:#fecaca,stroke:#ef4444
    style G fill:#bbf7d0,stroke:#22c55e
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎭 1. Introduction to GANs

> **GAN (Generative Adversarial Network)** is a neural network that **generates fake data which looks like real data.**

<div align="center">

| 🎨 Examples | ⚠️ Disadvantages |
|:---|:---|
| **Ghibli-style image trend** | **Training is unstable** |
| **Deepfakes** | **Hard to evaluate** (no single score tells you the images are good) |

</div>

### 💡 The core idea

Two networks play a game. One tries to **create convincing fakes**, the other tries to **catch them**. Because each one pushes the other to get better, the fakes slowly become more realistic.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧩 2. GAN Architecture

A GAN has **2 neural networks**: the **Generator (G)** and the **Discriminator (D)**.

<div align="center">
  <img src="assets/gan-architecture.svg" alt="GAN architecture: generator and discriminator" width="95%"/>
</div>

<div align="center">

| Network | Job | Analogy |
|:---:|:---|:---:|
| 🎨 **Generator (G)** | **Creates fake data** from random noise | 🦹 **Chor (thief)** |
| 🔍 **Discriminator (D)** | **Tries to identify** whether data is real or fake | 👮 **Police** |

</div>

> [!TIP]
> **Both improve through competition.** The thief gets better at faking, so the police get better at spotting, and the cycle repeats.

### 🎲 The minimax game (the math behind it)

The original GAN paper describes the two networks as playing a **two-player minimax game**:

$$\min_G \max_D \; V(D,G) = \mathbb{E}_{x}\big[\log D(x)\big] + \mathbb{E}_{z}\big[\log\big(1 - D(G(z))\big)\big]$$

<div align="center">

| Player | Goal | In plain words |
|:---:|:---|:---|
| 🔍 **D** | **Maximize** `V` | Output **1** for real images and **0** for fakes |
| 🎨 **G** | **Minimize** `V` | Make `D(G(z))` as close to **1** as possible |

</div>

> [!NOTE]
> In practice the generator is trained with the **non-saturating loss** `-log(D(G(z)))`, exactly the **G_loss in these notes**. Early in training the discriminator wins easily, and the original term `log(1 - D(G(z)))` gives the generator almost no gradient to learn from. Flipping it to `-log(D(G(z)))` gives strong gradients when the generator is losing.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🎨 3. Generator Network

The generator takes a **noise vector** (random values) and **expands** it step by step into an **image** of size **64 x 64 x 3**. This is called **upsampling (expansion)**.

<div align="center">
  <img src="assets/generator-vs-discriminator.svg" alt="Generator upsampling and discriminator downsampling" width="95%"/>
</div>

<div align="center">

| Stage | Size | Layer type |
|:---:|:---:|:---|
| Input noise `z` | **100** | Random values |
| Hidden 1 | **256** | Fully connected (Dense): `y = Wz + b` |
| Hidden 2 | **512** | Fully connected (Dense) |
| Hidden 3 | **1024** | Fully connected (Dense) |
| Output | **64 x 64 x 3** | Generated image |

</div>

### 🎲 Why start from noise? (the latent space)

<div align="center">

| Idea | Explanation |
|:---|:---|
| **Noise vector `z`** | 100 random numbers, usually drawn from a **normal distribution** |
| **Variety** | A **different `z` gives a different face**, so noise is the source of diversity |
| **Latent space** | The space of all possible `z` vectors. The generator learns a **map from latent space to images** |
| **Smooth blending** | Moving gradually from one `z` to another usually **morphs one face into another** (latent interpolation) |

</div>

> [!TIP]
> Without random noise, the generator would produce the **same image every time**.

### 🧱 DCGAN: Deep Convolutional GAN

**DCGAN** improves the generator by using **convolutions** instead of only dense layers:

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#a855f7','lineColor':'#a855f7','fontSize':'15px'}}}%%
flowchart LR
    N(["🎲 Noise"]) --> D1["Dense<br/>(fully connected)<br/>x = Wz + b"]
    D1 --> R["Reshape into<br/>feature map"]
    R --> T1["Transposed Conv<br/>+ ReLU<br/>16 x 16"]
    T1 --> T2["Transposed Conv<br/>+ ReLU<br/>32 x 32"]
    T2 --> O(["🖼️ Generated image<br/>64 x 64 x 3"])
    style N fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

### 🆚 DCGAN vs Vanilla GAN

<div align="center">

| | 🧪 Vanilla GAN | 🧱 DCGAN |
|:---|:---|:---|
| **Layers** | Dense (fully connected) layers | Convolution and **transposed convolution** layers |
| **Best for** | Basic image generation | **Better suited to images** |
| **Used in this notebook** | ✅ `vanilla_gan.ipynb` | Covered as the next step |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📂 4. Setting Up the CelebA Dataset

**CelebA** (CelebFaces Attributes) is a large dataset of **celebrity face photos**. It is a popular choice for learning face generation.

<div align="center">

| Step | What to do |
|:---:|:---|
| **1** | Download the CelebA images |
| **2** | **Resize and crop** every image to **64 x 64** |
| **3** | Convert to tensors and **normalize pixels to [-1, 1]** |
| **4** | Load in **batches** with a `DataLoader` |

</div>

> [!NOTE]
> The code in sections 4 to 9 is a **clear, illustrative PyTorch version** that follows the architecture in these notes. Adapt names, paths and hyperparameters to your own notebook.

```python
import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

transform = transforms.Compose([
    transforms.Resize(64),
    transforms.CenterCrop(64),
    transforms.ToTensor(),
    transforms.Normalize((0.5, 0.5, 0.5), (0.5, 0.5, 0.5)),   # pixels -> [-1, 1]
])

# ImageFolder expects at least one sub-folder: data/celeba/images/xxxx.jpg
dataset = datasets.ImageFolder("data/celeba", transform=transform)
loader = DataLoader(dataset, batch_size=128, shuffle=True)

device = "cuda" if torch.cuda.is_available() else "cpu"
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔧 5. Generator Implementation

The generator follows the notes: **100 → 256 → 512 → 1024 → 64 x 64 x 3** with dense layers.

```python
import torch.nn as nn

class Generator(nn.Module):
    def __init__(self, z_dim=100, img_shape=(3, 64, 64)):
        super().__init__()
        self.img_shape = img_shape
        out_dim = 3 * 64 * 64
        self.net = nn.Sequential(
            nn.Linear(z_dim, 256),   nn.LeakyReLU(0.2),
            nn.Linear(256, 512),     nn.LeakyReLU(0.2),
            nn.Linear(512, 1024),    nn.LeakyReLU(0.2),
            nn.Linear(1024, out_dim),
            nn.Tanh(),               # matches the [-1, 1] normalization
        )

    def forward(self, z):
        return self.net(z).view(-1, *self.img_shape)

G = Generator().to(device)
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔍 6. Discriminator Network

The discriminator is a **binary classifier**. It receives a **real** or a **fake** image and outputs **0 or 1**:

<div align="center">

| Output | Meaning |
|:---:|:---|
| **0** | ❌ Fake |
| **1** | ✅ Real |

</div>

**Generator = upsampling**, **Discriminator = downsampling.** The discriminator shrinks the image down to a single probability:

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#dbeafe','primaryBorderColor':'#3b82f6','lineColor':'#3b82f6','fontSize':'15px'}}}%%
flowchart LR
    I(["🖼️ Real or Fake<br/>64 x 64 x 3"]) --> F["Flatten"] --> L1["Linear + LeakyReLU<br/>1024"] --> L2["Linear + LeakyReLU<br/>512"] --> L3["Linear + LeakyReLU<br/>256"] --> S["Sigmoid"] --> O(["0 / 1"])
    style I fill:#fde68a,stroke:#f59e0b
    style O fill:#bbf7d0,stroke:#22c55e
```

### 📉 Generator loss

$$G_{loss} = -\log\big(D(G(z))\big)$$

`D(G(z))` is the **probability that the generated data is real**. The generator **wants this probability to be close to 1**.

<div align="center">

| If `D(G(z))` is | Then `G_loss` | Meaning |
|:---:|:---:|:---|
| **0** | `-log(0)` = **∞** | The discriminator **easily identified** the generated image as fake |
| **1** | `-log(1)` = **0** | The generator **finally fooled** the discriminator |

</div>

### 🔢 Turning a G-loss value into a probability

Because `G_loss = -log(D(G(z)))`, you can recover what the discriminator believes: **`D(G(z)) = e^(-G_loss)`**.

<div align="center">

| G-loss (from the log) | `D(G(z))` | The discriminator thinks the fake is real with a chance of about |
|:---:|:---:|:---|
| 5.4614 | **0.004** | 0.4 % (very sure it is fake) |
| 3.7285 | **0.024** | 2.4 % |
| 3.0833 | **0.046** | 4.6 % |
| 2.1737 | **0.114** | 11 % |
| 1.8481 | **0.158** | 16 % |
| 0 | **1.0** | 100 % (generator fully fooled D) |

</div>

### 📉 Discriminator loss

$$D_{loss} = -\Big[\log\big(D(x)\big) + \log\big(1 - D(G(z))\big)\Big]$$

- `log(D(x))`: reward D for calling **real** images real.
- `log(1 - D(G(z)))`: reward D for calling **fake** images fake.

> [!IMPORTANT]
> Both losses are **Binary Cross Entropy (BCE)**. That is why BCE is added to the discriminator network in the notes.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔨 7. Discriminator Implementation

Follows the notes: **64 x 64 x 3 → 1024 → 512 → 256 → Sigmoid (0 / 1)**, with Linear + LeakyReLU layers.

```python
class Discriminator(nn.Module):
    def __init__(self, img_dim=3 * 64 * 64):
        super().__init__()
        self.net = nn.Sequential(
            nn.Flatten(),
            nn.Linear(img_dim, 1024), nn.LeakyReLU(0.2),
            nn.Linear(1024, 512),     nn.LeakyReLU(0.2),
            nn.Linear(512, 256),      nn.LeakyReLU(0.2),
            nn.Linear(256, 1),
            nn.Sigmoid(),             # probability that the image is real
        )

    def forward(self, x):
        return self.net(x)

D = Discriminator().to(device)
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔥 8. Training the GAN

Every batch has **two small training steps**: first the discriminator, then the generator.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#f3e8ff','primaryBorderColor':'#a855f7','lineColor':'#a855f7','fontSize':'15px'}}}%%
flowchart TD
    A["📦 Take a real batch<br/>and sample noise z"] --> B["🎨 Generate fake = G(z)"]
    B --> C["🔍 Train D<br/>real → label 1<br/>fake → label 0"]
    C --> D["🎨 Train G<br/>pass fake to D<br/>target label 1 (fool D)"]
    D --> E["📝 Log G-loss and D-loss"]
    E --> A
    style C fill:#dbeafe,stroke:#3b82f6
    style D fill:#fce7f3,stroke:#ec4899
```

```python
criterion = nn.BCELoss()
opt_g = torch.optim.Adam(G.parameters(), lr=2e-4, betas=(0.5, 0.999))
opt_d = torch.optim.Adam(D.parameters(), lr=2e-4, betas=(0.5, 0.999))

EPOCHS = 5
for epoch in range(1, EPOCHS + 1):
    for i, (real, _) in enumerate(loader, 1):
        real = real.to(device)
        b = real.size(0)
        ones  = torch.ones(b, 1, device=device)
        zeros = torch.zeros(b, 1, device=device)

        # ---- 1) Train the Discriminator ----
        z = torch.randn(b, 100, device=device)
        fake = G(z)
        d_loss = criterion(D(real), ones) + criterion(D(fake.detach()), zeros)
        opt_d.zero_grad(); d_loss.backward(); opt_d.step()

        # ---- 2) Train the Generator ----
        g_loss = criterion(D(fake), ones)        # = -log(D(G(z)))
        opt_g.zero_grad(); g_loss.backward(); opt_g.step()

        if i % 50 == 1:
            print(f"for epoch: {epoch}/{EPOCHS} ... batch: {i} "
                  f"... G-loss: {g_loss.item():.4f} ... D-loss: {d_loss.item():.4f}")
```

<div align="center">

| 🔑 Training detail | Why |
|:---|:---|
| `fake.detach()` in the D step | Stops D's update from changing G |
| `criterion(D(fake), ones)` in the G step | Same as `-log(D(G(z)))`, the generator loss from the notes |
| Adam with `betas=(0.5, 0.999)` | A common, stable choice for GANs |

</div>

### ⚙️ Hyperparameters used in the illustrative code

<div align="center">

| Setting | Value | Why |
|:---|:---:|:---|
| Noise size (`z`) | **100** | As in the notes |
| Image size | **64 x 64 x 3** | As in the notes |
| Batch size | **128** | Assumed here; adjust to your GPU memory |
| Learning rate | **2e-4** | Common GAN default |
| Adam betas | **(0.5, 0.999)** | Lower `beta1` helps stability |
| LeakyReLU slope | **0.2** | Keeps gradients flowing for negative values |
| Loss | **BCE** | Matches the G and D losses above |
| Epochs | **5** | As in the logged run (`epoch: 1/5`) |

</div>

### 📏 How big is the job?

- **CelebA has 202,599 images.** With a batch size of 128 that is about **1,583 batches per epoch**, which fits the log, where the batch counter reaches **1551** during epoch 1.
- The dense architecture above has roughly **13.3 million** generator parameters and **13.2 million** discriminator parameters. Most come from the layer that touches the flattened image (64 x 64 x 3 = **12,288** values). This is one reason **convolutional (DCGAN) layers** work better for images: they reuse weights and need far fewer parameters.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🌄 9. Generated Fake Images

After each epoch, feed fresh random noise to the generator and **plot the faces as a grid**.

```python
import matplotlib.pyplot as plt
from torchvision.utils import make_grid

def show_fake_images(epoch, n=8):
    G.eval()
    with torch.no_grad():
        z = torch.randn(n, 100, device=device)
        imgs = G(z).cpu()
    G.train()

    imgs = (imgs + 1) / 2                      # [-1, 1] -> [0, 1]
    grid = make_grid(imgs, nrow=4)             # 8 faces in a 4 x 2 grid
    plt.figure(figsize=(8, 5))
    plt.imshow(grid.permute(1, 2, 0))
    plt.title(f"epoch {epoch}")
    plt.axis("off")
    plt.show()
```

Call `show_fake_images(epoch)` at the end of every epoch to watch the generator improve.

> [!TIP]
> **Use the same noise every epoch.** Create it once (`fixed_z = torch.randn(8, 100, device=device)`) and pass `fixed_z` to the generator inside `show_fake_images`. The grids from different epochs then show the **same eight latent points**, so you can compare progress fairly.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📈 10. Output After the 1st and 2nd Epoch

Real output from the `vanilla_gan.ipynb` Colab notebook (5 epochs planned).

### 🖼️ Generated faces after epoch 1

<div align="center">
  <img src="assets/epoch1-generated-faces.png" alt="Faces generated by the vanilla GAN after epoch 1" width="75%"/>
  <br/>
  <sub><i>Eight faces generated after epoch 1 (photo of the Colab output)</i></sub>
</div>

> [!NOTE]
> After just one epoch the faces are **blurry and noisy**, but the generator has already learned a face layout: head shape, eyes, nose, mouth and hair position. Quality improves with more training.

### 🧾 Logged losses

<div align="center">

| Epoch | Batch | G-loss | D-loss |
|:---:|:---:|:---:|:---:|
| 1 / 5 | 1201 | 3.7285 | 0.2460 |
| 1 / 5 | 1251 | 5.4614 | 0.2041 |
| 1 / 5 | 1301 | 3.7949 | 0.3452 |
| 1 / 5 | 1351 | 3.2373 | 0.2913 |
| 1 / 5 | 1401 | 3.8227 | 0.2338 |
| 1 / 5 | 1451 | 3.8364 | 0.3025 |
| 1 / 5 | 1501 | 2.1737 | 0.5776 |
| 1 / 5 | 1551 | 3.0833 | 0.2638 |
| **2 / 5** | 1 | 3.1223 | 0.1461 |
| **2 / 5** | 51 | 1.8481 | 0.3513 |
| **2 / 5** | 101 | 2.8171 | 0.2623 |
| **2 / 5** | 151 | 2.4852 | 0.2517 |
| **2 / 5** | 201 | 3.4844 | 0.2548 |

</div>

<div align="center">
  <img src="assets/loss-curve.png" alt="Generator and discriminator loss values from epochs 1 and 2" width="90%"/>
</div>

### 🔍 How to read it

- **D-loss stays low** (about 0.15 to 0.58): the discriminator is doing well at telling real from fake.
- **G-loss is higher** (about 1.8 to 5.5): since `G_loss = -log(D(G(z)))`, a value like 3.73 means `D(G(z))` is only about **0.02**, so the discriminator catches most fakes.
- The generator's loss **moves up and down** because both networks keep adapting to each other. This is normal, and it is why GAN training is called **unstable**.

> [!WARNING]
> GAN losses are **not a quality score**. Because GANs are hard to evaluate, always **look at the generated images** as well as the numbers.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🚑 11. Common Problems and Fixes

<div align="center">

| 🩺 Problem | 👀 What you see | 🛠️ Common fixes |
|:---|:---|:---|
| **Mode collapse** | The generator makes the **same or very similar faces** for different noise | Lower the learning rate, try a Wasserstein-style loss, keep batches diverse |
| **Discriminator too strong** | D-loss near 0, G-loss keeps climbing, fakes stop improving | Use the non-saturating G loss, label smoothing, add small noise to D inputs, make D weaker |
| **Generator too strong** | D-loss stays high, D cannot separate real from fake | Strengthen D (more capacity or more D steps) |
| **Unstable or oscillating losses** | Losses swing up and down with no trend | Adam with `beta1 = 0.5`, tune the learning rate, add normalization layers |
| **Blurry or noisy images** | Faces look smudged (as after epoch 1) | Train longer, switch to **DCGAN** convolution layers |
| **Washed-out or black images** | Colors look wrong when plotted | Match the **[-1, 1]** normalization and the **Tanh** output, then map back with `(x + 1) / 2` |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 💡 12. Tips for Better Results

- 🎯 **Normalize images to [-1, 1]** and end the generator with **Tanh**.
- 🌊 Use **LeakyReLU** in the discriminator so gradients do not die on negative inputs.
- ⚖️ Keep the two networks **balanced**. If one gets too far ahead, the other cannot learn.
- 🏷️ Try **one-sided label smoothing**: use `0.9` instead of `1.0` as the "real" label.
- 🧪 Use a **fixed noise batch** to compare epochs.
- 💾 **Save checkpoints** of `G` and `D` after every epoch.
- 👀 **Look at the images**, not only the loss values.
- ⚡ Train on a **GPU** (for example a Colab GPU runtime). Dense GANs on 64 x 64 images are slow on a CPU.

```python
# Save and reload a trained generator
torch.save(G.state_dict(), "generator_epoch2.pth")
G.load_state_dict(torch.load("generator_epoch2.pth", map_location=device))
```

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📏 13. How to Evaluate a GAN

The notes list **"hard to evaluate"** as a disadvantage. These are the usual approaches:

<div align="center">

| Method | What it measures | Reading it |
|:---|:---|:---|
| 👀 **Visual inspection** | Do the faces look real and varied? | Simple and always useful |
| 📊 **Inception Score (IS)** | Image quality **and** variety, using a pretrained classifier | **Higher** is better |
| 📐 **FID** (Fréchet Inception Distance) | How close the **statistics of generated images** are to real images | **Lower** is better |
| 🔁 **Diversity check** | Do different noise vectors give different faces? | Detects mode collapse |

</div>

> [!NOTE]
> FID compares feature statistics, so it needs **many generated images** (thousands) to be reliable. Raw **G-loss and D-loss are not quality scores**.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🧱 14. Next Step: DCGAN Code

Swap the dense networks for **convolutional** ones. The **training loop stays exactly the same**; only `G` and `D` change.

```python
class DCGANGenerator(nn.Module):
    def __init__(self, z_dim=100):
        super().__init__()
        self.fc = nn.Sequential(nn.Linear(z_dim, 256 * 16 * 16), nn.ReLU(True))
        self.net = nn.Sequential(
            nn.ConvTranspose2d(256, 128, 4, 2, 1), nn.BatchNorm2d(128), nn.ReLU(True),  # 16 -> 32
            nn.ConvTranspose2d(128, 64, 4, 2, 1),  nn.BatchNorm2d(64),  nn.ReLU(True),  # 32 -> 64
            nn.Conv2d(64, 3, 3, 1, 1), nn.Tanh(),                                        # 64 x 64 x 3
        )

    def forward(self, z):
        x = self.fc(z).view(-1, 256, 16, 16)      # reshape into a feature map
        return self.net(x)


class DCGANDiscriminator(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(3, 64, 4, 2, 1),    nn.LeakyReLU(0.2, True),                          # 64 -> 32
            nn.Conv2d(64, 128, 4, 2, 1),  nn.BatchNorm2d(128), nn.LeakyReLU(0.2, True),     # 32 -> 16
            nn.Conv2d(128, 256, 4, 2, 1), nn.BatchNorm2d(256), nn.LeakyReLU(0.2, True),     # 16 -> 8
            nn.Flatten(),
            nn.Linear(256 * 8 * 8, 1), nn.Sigmoid(),
        )

    def forward(self, x):
        return self.net(x)

G = DCGANGenerator().to(device)
D = DCGANDiscriminator().to(device)
```

<div align="center">

| | 🧪 Dense (vanilla) version | 🧱 Convolutional (DCGAN) version |
|:---|:---:|:---:|
| **Generator parameters** | about **13.3 M** | about **7.3 M** |
| **Discriminator parameters** | about **13.2 M** | about **0.7 M** |
| **Spatial path (G)** | flat vector to flat image | 16 x 16 → 32 x 32 → 64 x 64 |
| **Spatial path (D)** | flatten the whole image first | 64 → 32 → 16 → 8 with strided convolutions |

</div>

### 📜 The DCGAN design guidelines

- Use **strided convolutions** in D and **transposed convolutions** in G, instead of pooling.
- Use **batch normalization** in both networks.
- Avoid large fully connected hidden layers.
- **ReLU** in G (Tanh on the output) and **LeakyReLU** in D.

> [!NOTE]
> The parameter counts are for the illustrative code above, counted by hand from the layer sizes. Check them with `sum(p.numel() for p in G.parameters())` on your own model.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🌍 15. GAN Variants and Applications

### 🧬 Popular variants

<div align="center">

| Variant | Year | Key idea |
|:---|:---:|:---|
| **Vanilla GAN** | 2014 | Dense generator and discriminator (these notes) |
| **cGAN** (Conditional GAN) | 2014 | Feed a **label** to G and D so you can generate a **chosen class** |
| **DCGAN** | 2015 | Convolutional layers for images |
| **SRGAN** | 2016 | **Super-resolution**: sharpen low-resolution images |
| **Pix2Pix** | 2016 | Paired **image-to-image translation** (sketch to photo) |
| **WGAN** | 2017 | Wasserstein loss for **more stable training** |
| **CycleGAN** | 2017 | **Unpaired** translation, such as horse to zebra |
| **StyleGAN** | 2018 | High-quality, controllable **face generation** |

</div>

### 🚀 Applications

<div align="center">

| 🖼️ Image generation | 🔍 Super-resolution | 🎨 Style transfer |
|:---:|:---:|:---:|
| Faces, art, designs | Upscale and restore photos | Ghibli-style looks |
| **🧪 Data augmentation** | **🔄 Image translation** | **🎭 Deepfakes** |
| More training data for small datasets | Day to night, sketch to photo | Face swapping (see responsible use) |

</div>

> [!NOTE]
> Many recent image tools also use other model families, such as **diffusion models**. GANs remain important for learning the idea of **adversarial training** and are still widely used in research and applications.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🤝 16. Responsible Use

GANs can create very realistic fake images, so use them carefully.

<div align="center">

| ✅ Do | ❌ Don't |
|:---|:---|
| **Label** generated media as synthetic | Pass off fake images or videos as real |
| Get **consent** before using someone's face | Impersonate people or spread misinformation |
| Respect each **dataset's license and terms** | Ignore privacy of the people in the data |

</div>

> [!WARNING]
> CelebA contains photos of **real people** and is distributed for **non-commercial research use**. Always read the dataset's current terms before using it in a project.

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 📖 17. Glossary and FAQ

### 📚 Glossary

<div align="center">

| Term | Meaning |
|:---|:---|
| **Latent vector / noise (`z`)** | The random numbers fed to the generator |
| **Adversarial** | Two networks with **opposing goals** training against each other |
| **Upsampling** | Making data **larger** step by step (generator) |
| **Downsampling** | Making data **smaller** step by step (discriminator) |
| **Sigmoid** | Squashes a number into a **0 to 1** probability |
| **BCE** | Binary Cross Entropy: the loss for **two-class** problems |
| **Epoch** | One full pass over the training data |
| **Batch** | A small group of images processed together |
| **Mode collapse** | The generator repeats a few outputs |
| **FID** | A score that compares generated and real image statistics (lower is better) |

</div>

### ❓ FAQ

<details>
<summary><b>Is a GAN supervised or unsupervised?</b></summary>

It needs **no human-written labels**. The "real" and "fake" labels are created automatically during training (real images get 1, generated images get 0), so it is usually described as **unsupervised** (or self-supervised) learning.

</details>

<details>
<summary><b>Why use <code>fake.detach()</code> when training the discriminator?</b></summary>

It stops gradients from flowing back into the generator during the **D step**. In that step only the discriminator should change.

</details>

<details>
<summary><b>Why does the generator loss target the label 1?</b></summary>

The generator wants the discriminator to say **"real"** for its fakes. Using BCE with target 1 on `D(G(z))` is the same as `-log(D(G(z)))`.

</details>

<details>
<summary><b>Why Tanh in the generator and Sigmoid in the discriminator?</b></summary>

**Tanh** outputs values in **[-1, 1]**, matching the normalized images. **Sigmoid** outputs a **0 to 1 probability**, which is what BCE expects.

</details>

<details>
<summary><b>Should the losses go to zero?</b></summary>

No. If either loss collapses to 0 the other network has stopped learning. A healthy GAN keeps both networks **competing**, so losses bounce around.

</details>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🔗 18. Further Reading

<div align="center">

| 📄 Resource | Link |
|:---|:---|
| **Generative Adversarial Nets** (Goodfellow et al., 2014) | [arxiv.org/abs/1406.2661](https://arxiv.org/abs/1406.2661) |
| **DCGAN paper** (Radford et al., 2015) | [arxiv.org/abs/1511.06434](https://arxiv.org/abs/1511.06434) |
| **PyTorch DCGAN tutorial** | [pytorch.org/tutorials/beginner/dcgan_faces_tutorial.html](https://pytorch.org/tutorials/beginner/dcgan_faces_tutorial.html) |
| **CelebA dataset page** | [mmlab.ie.cuhk.edu.hk/projects/CelebA.html](https://mmlab.ie.cuhk.edu.hk/projects/CelebA.html) |

</div>

<img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,2,24&height=3" width="100%"/>

## 🗺️ Quick Summary

```mermaid
mindmap
  root((GAN))
    Idea
      Generates fake data
      Looks like real data
      Ghibli trend
      Deepfakes
    Generator
      Noise 100
      Dense layers
      Upsampling
      Image 64x64x3
    Discriminator
      Real or fake
      Downsampling
      Sigmoid 0 or 1
    Losses
      G loss = -log D of G z
      D loss uses real and fake
      BCE
    Training
      Train D then G
      CelebA faces
      5 epochs
    Variants
      Vanilla GAN
      DCGAN
    Limits
      Unstable training
      Hard to evaluate
      Mode collapse
    Evaluate
      Visual check
      FID
      Inception Score
    Variants
      cGAN
      WGAN
      CycleGAN
      StyleGAN
```

<br/>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0ea5e9,50:a855f7,100:f43f5e&height=140&section=footer" width="100%"/>

### ✍️ Made with ❤️ by **Sayan Pal**

<a href="https://www.linkedin.com/in/sayanpal04/">
  <img src="https://img.shields.io/badge/Connect%20on%20LinkedIn-Sayan%20Pal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
</a>

<br/><br/>

<sub>⭐ If these notes helped you, drop a star on the repo and share it with a friend!</sub>

</div>
