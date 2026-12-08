# AI Job Mixer — Design Audit

Scanned: `aijm-combined.html` (including embedded `#studioSrc`) + 15 files in `pages/*.html` (16 HTML files total).  
*Note: Counts of `15`/`30`/`45` reflect the ~1,090-line base `<style>` currently duplicated inline across `aijm-combined.html` and 14 `pages/*.html` files.*

---

## 1. Distinct Values & Icon Inventory

### 1.1 Font Sizes (90 distinct values across `font-size` and `font` shorthand)

| Value | Count | Files |
|---|---:|---|
| `14px` | 516 | all 16 files |
| `13px` | 428 | all 16 files |
| `14.5px` | 366 | all 16 files |
| `11px` | 363 | all 16 files |
| `13.5px` | 345 | all 16 files |
| `12.5px` | 333 | all 16 files |
| `12px` | 271 | all 16 files |
| `15px` | 250 | all 16 files |
| `17px` | 243 | all 16 files |
| `16px` | 221 | all 16 files |
| `18px` | 185 | all 16 files |
| `11.5px` | 164 | all 16 files |
| `20px` | 103 | all 16 files |
| `22px` | 92 | all 16 files |
| `1em` | 64 | shell + 14 pages |
| `10.5px` | 58 | all 16 files |
| `24px` | 49 | all 16 files |
| `19px` | 48 | shell + 14 pages |
| `34px` | 46 | shell + 14 pages |
| `26px` | 34 | all 16 files |
| `1.5cqw` | 30 | shell + 14 pages |
| `30px` | 30 | shell + 14 pages |
| `clamp(22px,2.4vw,34px)` | 30 | shell + 14 pages |
| `max(8px,.75cqw)` | 30 | shell + 14 pages |
| `max(9px,.95cqw)` | 30 | shell + 14 pages |
| `10px` | 23 | all 16 files |
| `28px` | 18 | all 16 files |
| `1.4cqw` | 15 | shell + 14 pages |
| `2.6cqw` | 15 | shell + 14 pages |
| `36px` | 15 | shell + 14 pages |
| `8.6px` | 15 | shell + 14 pages |
| `9cqw` | 15 | shell + 14 pages |
| `clamp(17px,1.5vw,20px)` | 15 | shell + 14 pages |
| `clamp(17px,1.6vw,21px)` | 15 | shell + 14 pages |
| `clamp(18px,1.6vw,24px)` | 15 | shell + 14 pages |
| `clamp(18px,1.7vw,22px)` | 15 | shell + 14 pages |
| `clamp(20px,1.8vw,26px)` | 15 | shell + 14 pages |
| `clamp(20px,2vw,26px)` | 15 | shell + 14 pages |
| `clamp(24px,2.4vw,32px)` | 15 | shell + 14 pages |
| `clamp(24px,2.6vw,34px)` | 15 | shell + 14 pages |
| `clamp(26px,2.6vw,38px)` | 15 | shell + 14 pages |
| `clamp(26px,3vw,42px)` | 15 | shell + 14 pages |
| `clamp(28px,3.4vw,46px)` | 15 | shell + 14 pages |
| `clamp(30px,3.4vw,44px)` | 15 | shell + 14 pages |
| `clamp(30px,3.6vw,56px)` | 15 | shell + 14 pages |
| `clamp(30px,3vw,46px)` | 15 | shell + 14 pages |
| `clamp(34px,4vw,56px)` | 15 | shell + 14 pages |
| `clamp(40px,4.7vw,76px)` | 15 | shell + 14 pages |
| `clamp(40px,5vw,72px)` | 15 | shell + 14 pages |
| `clamp(40px,6.4vw,104px)` | 15 | shell + 14 pages |
| `clamp(52px,9.4vw,150px)` | 15 | shell + 14 pages |
| `clamp(56px,7vw,100px)` | 15 | shell + 14 pages |
| `clamp(80px,16vw,240px)` | 15 | shell + 14 pages |
| `max(10px,.9cqw)` | 15 | shell + 14 pages |
| `max(10px,1.05cqw)` | 15 | shell + 14 pages |
| `max(8px,.85cqw)` | 15 | shell + 14 pages |
| `max(9px,.9cqw)` | 15 | shell + 14 pages |
| `15.5px` | 11 | `aijm-combined.html`, `dashboard.html`, `linkedin.html`, `portfolio-public.html`, `pricing.html`, `profile.html`, `support.html` |
| `clamp(22px,2.6cqi,30px)` | 6 | `aijm-combined.html`, `portfolio-public.html` |
| `8.5px` | 5 | `aijm-combined.html`, `portfolio-public.html` |
| `16.5px` | 4 | `career-news.html`, `privacy.html`, `quiz.html`, `terms.html` |
| `.5em` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `2em` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(14px,1.5cqi,17px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(15px,1.4cqi,17px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(17px,2cqi,22px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(18px,2cqi,22px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(18px,2cqi,23px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(18px,4cqi,34px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(20px,2.4cqi,28px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(20px,4.4cqi,40px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(26px,3.6cqi,44px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(32px,5cqi,60px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(44px,8.2cqi,112px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(44px,8cqi,100px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `9.5px` | 2 | `aijm-combined.html` |
| `clamp(22px,2.4vw,28px)` | 2 | `privacy.html`, `terms.html` |
| `21px` | 1 | `portfolios.html` |
| `clamp(21px,2.2vw,26px)` | 1 | `portfolios.html` |
| `clamp(21px,2.4vw,28px)` | 1 | `dashboard.html` |
| `clamp(22px,2.6vw,30px)` | 1 | `onboarding.html` |
| `clamp(24px,3vw,34px)` | 1 | `portfolios.html` |
| `clamp(26px,3.2vw,40px)` | 1 | `career-news.html` |
| `clamp(26px,3.4vw,38px)` | 1 | `quiz.html` |
| `clamp(26px,3vw,38px)` | 1 | `support.html` |
| `clamp(28px,3.2vw,40px)` | 1 | `pricing.html` |
| `clamp(28px,3.6vw,44px)` | 1 | `career-news.html` |
| `clamp(30px,4vw,44px)` | 1 | `sign-in.html` |
| `clamp(38px,4.2vw,50px)` | 1 | `pricing.html` |
| `clamp(40px,6vw,84px)` | 1 | `all-tools.html` |

### 1.2 Border Radii (25 distinct values)

| Value | Count | Files |
|---|---:|---|
| `999px` | 913 | all 16 files |
| `50%` | 738 | all 16 files |
| `16px` | 174 | all 16 files |
| `18px` | 136 | all 16 files |
| `12px` | 128 | all 16 files |
| `14px` | 120 | all 16 files |
| `10px` | 109 | shell + 14 pages |
| `4px` | 104 | shell + 14 pages |
| `8px` | 67 | all 16 files |
| `3px` | 48 | all 16 files |
| `22px` | 33 | all 16 files |
| `2px` | 33 | all 16 files |
| `.6cqw` | 30 | shell + 14 pages |
| `6px` | 16 | `aijm-combined.html`, `portfolio-public.html`, `profile.html` |
| `.3cqw .3cqw 0 0` | 15 | shell + 14 pages |
| `.4cqw` | 15 | shell + 14 pages |
| `.6cqw .6cqw 1.6cqw 1.6cqw` | 15 | shell + 14 pages |
| `.8cqw` | 15 | shell + 14 pages |
| `12px 12px 4px 4px` | 15 | shell + 14 pages |
| `20px` | 15 | shell + 14 pages |
| `5cqw 5cqw 1cqw 1cqw` | 15 | shell + 14 pages |
| `24px` | 6 | `aijm-combined.html`, `portfolio-public.html` |
| `0` | 4 | `aijm-combined.html`, `privacy.html`, `terms.html` |
| `26px` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `34px` | 2 | `aijm-combined.html` |

### 1.3 Spacing Values in `padding` / `margin` / `gap` (88 distinct tokens)

| Value | Count | Files |
|---|---:|---|
| `0` | 2440 | all 16 files |
| `10px` | 1471 | all 16 files |
| `14px` | 1172 | all 16 files |
| `12px` | 1107 | all 16 files |
| `8px` | 1103 | all 16 files |
| `6px` | 886 | all 16 files |
| `16px` | 795 | all 16 files |
| `18px` | 708 | all 16 files |
| `auto` | 464 | all 16 files |
| `20px` | 422 | all 16 files |
| `0px` | 304 | shell + 14 pages |
| `22px` | 301 | all 16 files |
| `24px` | 294 | all 16 files |
| `4px` | 275 | all 16 files |
| `5px` | 152 | all 16 files |
| `9px` | 132 | all 16 files |
| `3px` | 126 | all 16 files |
| `28px` | 124 | shell + 14 pages |
| `26px` | 107 | all 16 files |
| `7px` | 86 | shell + 14 pages |
| `2px` | 73 | all 16 files |
| `34px` | 60 | shell + 14 pages |
| `52px` | 50 | shell + 14 pages |
| `.5cqw` | 45 | shell + 14 pages |
| `30px` | 34 | shell + 14 pages |
| `.8cqw` | 30 | shell + 14 pages |
| `1.1cqw` | 30 | shell + 14 pages |
| `clamp(20px,3vw,32px)` | 30 | shell + 14 pages |
| `clamp(28px,5vw,56px)` | 30 | shell + 14 pages |
| `clamp(96px,12vw,170px)` | 30 | shell + 14 pages |
| `11px` | 17 | shell + 14 pages |
| `32px` | 17 | shell + 14 pages |
| `44px` | 17 | shell + 14 pages |
| `48px` | 17 | shell + 14 pages |
| `.06em` | 15 | shell + 14 pages |
| `.6cqw` | 15 | shell + 14 pages |
| `.9cqw` | 15 | shell + 14 pages |
| `11svh` | 15 | shell + 14 pages |
| `120px` | 15 | shell + 14 pages |
| `3.4cqw` | 15 | shell + 14 pages |
| `7.2cqw` | 15 | shell + 14 pages |
| `8svh` | 15 | shell + 14 pages |
| `90px` | 15 | shell + 14 pages |
| `96px` | 15 | shell + 14 pages |
| `clamp(110px,14vw,200px)` | 15 | shell + 14 pages |
| `clamp(18px,3vw,28px)` | 15 | shell + 14 pages |
| `clamp(18px,3vw,32px)` | 15 | shell + 14 pages |
| `clamp(20px,3vw,34px)` | 15 | shell + 14 pages |
| `clamp(22px,3vw,40px)` | 15 | shell + 14 pages |
| `clamp(24px,4svh,44px)` | 15 | shell + 14 pages |
| `clamp(32px,5vw,72px)` | 15 | shell + 14 pages |
| `clamp(36px,5vw,56px)` | 15 | shell + 14 pages |
| `clamp(64px,8vw,110px)` | 15 | shell + 14 pages |
| `clamp(72px,9vw,120px)` | 15 | shell + 14 pages |
| `clamp(80px,10vw,140px)` | 15 | shell + 14 pages |
| `clamp(80px,9vw,120px)` | 15 | shell + 14 pages |
| `clamp(18px,5cqi,56px)` | 9 | `aijm-combined.html`, `portfolio-public.html` |
| `13px` | 6 | `aijm-combined.html`, `portfolio-public.html`, `pricing.html` |
| `56px` | 6 | `aijm-combined.html`, `portfolio-public.html`, `portfolios.html`, `privacy.html`, `terms.html` |
| `clamp(24px,5cqi,64px)` | 6 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(48px,7cqi,88px)` | 6 | `aijm-combined.html`, `portfolio-public.html` |
| `40px` | 4 | `aijm-combined.html`, `privacy.html`, `terms.html` |
| `-34px` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `15px` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `7%` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `76px` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(20px,3cqi,32px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(24px,4cqi,56px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(40px,7cqi,96px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(56px,8cqi,100px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `clamp(80px,9cqi,120px)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `36px` | 2 | `privacy.html`, `terms.html` |
| `64px` | 2 | `pricing.html`, `support.html` |
| `104px` | 1 | `sign-in.html` |
| `130px` | 1 | `onboarding.html` |
| `140px` | 1 | `quiz.html` |
| `84px` | 1 | `all-tools.html` |
| `clamp(18px,3vw,30px)` | 1 | `onboarding.html` |
| `clamp(20px,3.2vw,30px)` | 1 | `support.html` |
| `clamp(20px,3vw,30px)` | 1 | `career-news.html` |
| `clamp(20px,4vw,32px)` | 1 | `quiz.html` |
| `clamp(20px,4vw,34px)` | 1 | `onboarding.html` |
| `clamp(20px,5vw,34px)` | 1 | `sign-in.html` |
| `clamp(22px,3.5vw,32px)` | 1 | `portfolios.html` |
| `clamp(30px,4vw,48px)` | 1 | `all-tools.html` |
| `clamp(42px,5.5vw,68px)` | 1 | `support.html` |
| `clamp(48px,6vw,76px)` | 1 | `pricing.html` |
| `clamp(48px,7vw,88px)` | 1 | `all-tools.html` |

### 1.4 Colors (125 hex + 102 `rgb`/`rgba` = 227 distinct values)

**Hex values (125):**

| Color | Count | Files |
|---|---:|---|
| `#2d1a30` | 183 | all 16 files |
| `#fff` | 161 | all 16 files |
| `#000` | 96 | all 16 files |
| `#f7eedc` | 72 | all 16 files |
| `#e1e58a` | 51 | all 16 files |
| `#8d7291` | 48 | shell + 14 pages |
| `#6b5270` | 47 | shell + 14 pages |
| `#9bbeb6` | 46 | shell + 14 pages |
| `#141215` | 45 | shell + 14 pages |
| `#ceb6d6` | 37 | all 16 files |
| `#fffaf0` | 35 | all 16 files |
| `#120a14` | 33 | all 16 files |
| `#5c4d5e` | 32 | shell + 14 pages |
| `#eee3ce` | 32 | shell + 14 pages |
| `#efe7f2` | 32 | shell + 14 pages |
| `#050405` | 30 | shell + 14 pages |
| `#0e0d0f` | 30 | shell + 14 pages |
| `#131114` | 30 | shell + 14 pages |
| `#2a262b` | 30 | shell + 14 pages |
| `#3a2140` | 30 | shell + 14 pages |
| `#4a3127` | 30 | shell + 14 pages |
| `#5a3a2c` | 30 | shell + 14 pages |
| `#5d3e62` | 30 | shell + 14 pages |
| `#d9c6a1` | 30 | shell + 14 pages |
| `#1b0f1e` | 29 | shell + 14 pages |
| `#1a1a1a` | 24 | all 16 files |
| `#9a2f2f` | 22 | shell + 14 pages |
| `#241526` | 19 | shell + 14 pages |
| `#3b2440` | 19 | shell + 14 pages |
| `#2a2a2a` | 18 | all 16 files |
| `#3f7a55` | 17 | shell + 14 pages |
| `#45294b` | 17 | shell + 14 pages |
| `#9a5b1e` | 17 | shell + 14 pages |
| `#eef3ec` | 17 | shell + 14 pages |
| `#fbf3e6` | 17 | shell + 14 pages |
| `#f0b38a` | 16 | shell + 14 pages |
| `#070607` | 15 | shell + 14 pages |
| `#0b0a0c` | 15 | shell + 14 pages |
| `#17101a` | 15 | shell + 14 pages |
| `#17151a` | 15 | shell + 14 pages |
| `#1a0f1c` | 15 | shell + 14 pages |
| `#1b181c` | 15 | shell + 14 pages |
| `#211326` | 15 | shell + 14 pages |
| `#221726` | 15 | shell + 14 pages |
| `#221f23` | 15 | shell + 14 pages |
| `#232024` | 15 | shell + 14 pages |
| `#24427a` | 15 | shell + 14 pages |
| `#2a1830` | 15 | shell + 14 pages |
| `#2a1d2c` | 15 | shell + 14 pages |
| `#2a272c` | 15 | shell + 14 pages |
| `#2c2530` | 15 | shell + 14 pages |
| `#2f1c35` | 15 | shell + 14 pages |
| `#3a2219` | 15 | shell + 14 pages |
| `#3a2341` | 15 | shell + 14 pages |
| `#3a2419` | 15 | shell + 14 pages |
| `#3f271c` | 15 | shell + 14 pages |
| `#43291f` | 15 | shell + 14 pages |
| `#4a2f22` | 15 | shell + 14 pages |
| `#4b4250` | 15 | shell + 14 pages |
| `#6f8fb4` | 15 | shell + 14 pages |
| `#765d7b` | 15 | shell + 14 pages |
| `#8a848d` | 15 | shell + 14 pages |
| `#a78fab` | 15 | shell + 14 pages |
| `#a98d5f` | 15 | shell + 14 pages |
| `#b7a0c2` | 15 | shell + 14 pages |
| `#b8463a` | 15 | shell + 14 pages |
| `#b8915a` | 15 | shell + 14 pages |
| `#bfc35f` | 15 | shell + 14 pages |
| `#c9a46c` | 15 | shell + 14 pages |
| `#d5c5a6` | 15 | shell + 14 pages |
| `#e0d07a` | 15 | shell + 14 pages |
| `#e5d9c6` | 15 | shell + 14 pages |
| `#e8eef8` | 15 | shell + 14 pages |
| `#e9d9b8` | 15 | shell + 14 pages |
| `#e9e4ea` | 15 | shell + 14 pages |
| `#efe4cf` | 15 | shell + 14 pages |
| `#f0f3b5` | 15 | shell + 14 pages |
| `#f2eef3` | 15 | shell + 14 pages |
| `#f6eedf` | 15 | shell + 14 pages |
| `#fbe7d3` | 15 | shell + 14 pages |
| `#fff7ec` | 15 | shell + 14 pages |
| `#111` | 14 | `aijm-combined.html`, `portfolio-public.html` |
| `#121212` | 9 | `aijm-combined.html`, `portfolio-public.html` |
| `#232323` | 9 | `aijm-combined.html`, `portfolio-public.html` |
| `#262626` | 8 | `aijm-combined.html`, `portfolio-public.html` |
| `#141414` | 7 | `aijm-combined.html`, `portfolio-public.html`, `portfolios.html` |
| `#ffac5f` | 5 | `aijm-combined.html`, `portfolios.html` |
| `#f66` | 4 | `aijm-combined.html` |
| `#161616` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#222` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#333` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#6b5a6d` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#be2eff` | 3 | `aijm-combined.html`, `portfolios.html` |
| `#c23a6a` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#ddd` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#e6457a` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#f2a0b6` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `#0e1311` | 2 | `portfolios.html` |
| `#12343b` | 2 | `portfolios.html` |
| `#151515` | 2 | `aijm-combined.html` |
| `#1f3a2e` | 2 | `portfolios.html` |
| `#6d6` | 2 | `aijm-combined.html` |
| `#6df` | 2 | `aijm-combined.html` |
| `#7cf29c` | 2 | `portfolios.html` |
| `#86f` | 2 | `aijm-combined.html` |
| `#8fd1c4` | 2 | `portfolios.html` |
| `#d98c3f` | 2 | `portfolios.html` |
| `#e4c46b` | 2 | `portfolios.html` |
| `#f2c94c` | 2 | `portfolios.html` |
| `#f6d` | 2 | `aijm-combined.html` |
| `#fd6` | 2 | `aijm-combined.html` |
| `#ff5b3a` | 2 | `portfolios.html` |
| `#ffffff` | 2 | `portfolios.html` |
| `#0c0c0d` | 1 | `portfolios.html` |
| `#111111` | 1 | `portfolios.html` |
| `#151317` | 1 | `portfolios.html` |
| `#262329` | 1 | `portfolios.html` |
| `#3a2a1c` | 1 | `portfolios.html` |
| `#3a3020` | 1 | `portfolios.html` |
| `#ddf5e6` | 1 | `portfolios.html` |
| `#e9efe6` | 1 | `portfolios.html` |
| `#efe4d2` | 1 | `portfolios.html` |
| `#f1ede6` | 1 | `portfolios.html` |
| `#f1efea` | 1 | `portfolios.html` |
| `#f3f7f6` | 1 | `portfolios.html` |

**RGB / RGBA values (102):**

| Color | Count | Files |
|---|---:|---|
| `rgba(0,0,0,.35)` | 111 | all 16 files |
| `rgba(45,26,48,.3)` | 95 | shell + 14 pages |
| `rgba(45,26,48,.1)` | 91 | shell + 14 pages |
| `rgba(247,238,220,.35)` | 89 | shell + 14 pages |
| `rgba(0,0,0,.6)` | 75 | shell + 14 pages |
| `rgba(247,238,220,.3)` | 75 | shell + 14 pages |
| `rgba(45,26,48,.14)` | 65 | all 16 files |
| `rgba(45,26,48,.25)` | 62 | shell + 14 pages |
| `rgba(247,238,220,.06)` | 60 | shell + 14 pages |
| `rgba(247,238,220,.07)` | 60 | shell + 14 pages |
| `rgba(45,26,48,.15)` | 60 | shell + 14 pages |
| `rgba(0,0,0,.7)` | 59 | shell + 14 pages |
| `rgba(247,238,220,.08)` | 59 | shell + 14 pages |
| `rgba(247,238,220,.1)` | 59 | shell + 14 pages |
| `rgba(0,0,0,.5)` | 52 | all 16 files |
| `rgba(247,238,220,.7)` | 49 | all 16 files |
| `rgba(45,26,48,.12)` | 46 | shell + 14 pages |
| `rgba(247,238,220,.18)` | 45 | shell + 14 pages |
| `rgba(247,238,220,.75)` | 45 | shell + 14 pages |
| `rgba(247,238,220,.8)` | 45 | shell + 14 pages |
| `rgba(45,26,48,.45)` | 45 | shell + 14 pages |
| `rgba(0,0,0,.55)` | 44 | shell + 14 pages |
| `rgba(0,0,0,.12)` | 33 | all 16 files |
| `rgba(0,0,0,.8)` | 30 | shell + 14 pages |
| `rgba(10,5,12,.5)` | 30 | shell + 14 pages |
| `rgba(206,182,214,.18)` | 30 | shell + 14 pages |
| `rgba(247,238,220,.12)` | 30 | shell + 14 pages |
| `rgba(247,238,220,.9)` | 30 | shell + 14 pages |
| `rgba(247,238,220,.92)` | 30 | shell + 14 pages |
| `rgba(45,26,48,.28)` | 30 | shell + 14 pages |
| `rgba(45,26,48,.55)` | 30 | shell + 14 pages |
| `rgba(247,238,220,.5)` | 29 | shell + 14 pages |
| `rgba(255,255,255,.12)` | 18 | all 16 files |
| `rgba(247,238,220,.6)` | 17 | shell + 14 pages |
| `rgba(247,238,220,.28)` | 16 | 14 pages (excl. `portfolio-public.html`) |
| `rgba(247,238,220,.45)` | 16 | shell + 14 pages |
| `rgba(247,238,220,.86)` | 16 | shell + 14 pages |
| `rgba(45,26,48,.08)` | 16 | shell + 14 pages |
| `rgba(0,0,0,.25)` | 15 | shell + 14 pages |
| `rgba(0,0,0,.4)` | 15 | shell + 14 pages |
| `rgba(0,0,0,.9)` | 15 | shell + 14 pages |
| `rgba(141,114,145,.35)` | 15 | shell + 14 pages |
| `rgba(154,91,30,.45)` | 15 | shell + 14 pages |
| `rgba(18,10,20,.55)` | 15 | shell + 14 pages |
| `rgba(18,10,20,.72)` | 15 | shell + 14 pages |
| `rgba(206,182,214,.28)` | 15 | shell + 14 pages |
| `rgba(206,182,214,.35)` | 15 | shell + 14 pages |
| `rgba(206,182,214,.38)` | 15 | shell + 14 pages |
| `rgba(225,229,138,.35)` | 15 | shell + 14 pages |
| `rgba(225,229,138,.4)` | 15 | shell + 14 pages |
| `rgba(225,229,138,.55)` | 15 | shell + 14 pages |
| `rgba(225,229,138,.9)` | 15 | shell + 14 pages |
| `rgba(247,226,180,.16)` | 15 | shell + 14 pages |
| `rgba(247,226,180,.25)` | 15 | shell + 14 pages |
| `rgba(247,238,220,.05)` | 15 | shell + 14 pages |
| `rgba(247,238,220,.14)` | 15 | 14 pages (excl. `portfolio-public.html`) |
| `rgba(247,238,220,.25)` | 15 | shell + 14 pages |
| `rgba(247,238,220,.4)` | 15 | shell + 14 pages |
| `rgba(247,238,220,.62)` | 15 | shell + 14 pages |
| `rgba(247,238,220,.82)` | 15 | shell + 14 pages |
| `rgba(247,238,220,.85)` | 15 | shell + 14 pages |
| `rgba(255,255,255,.018)` | 15 | shell + 14 pages |
| `rgba(255,255,255,.1)` | 15 | shell + 14 pages |
| `rgba(255,255,255,.18)` | 15 | shell + 14 pages |
| `rgba(255,255,255,.2)` | 15 | shell + 14 pages |
| `rgba(255,255,255,.65)` | 15 | shell + 14 pages |
| `rgba(45,26,48,.06)` | 15 | shell + 14 pages |
| `rgba(45,26,48,.2)` | 15 | shell + 14 pages |
| `rgba(45,26,48,.5)` | 15 | shell + 14 pages |
| `rgba(45,26,48,.6)` | 15 | shell + 14 pages |
| `rgba(0,0,0,.2)` | 8 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(0,0,0,.45)` | 8 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(0,0,0,.14)` | 6 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(0,0,0,.18)` | 4 | `aijm-combined.html`, `portfolio-public.html`, `portfolios.html` |
| `rgba(45,26,48,.22)` | 4 | `aijm-combined.html`, `support.html` |
| `rgba(0,0,0,.28)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(0,0,0,.3)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(10,6,12,.78)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(255,255,255,.14)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(255,255,255,.16)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(255,255,255,.35)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(255,255,255,.92)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `rgba(18,10,20,.92)` | 2 | `aijm-combined.html` |
| `rgba(247,238,220,.66)` | 2 | `quiz.html`, `sign-in.html` |
| `rgba(255,255,255,.08)` | 2 | `aijm-combined.html` |
| `rgba(45,26,48,.03)` | 2 | `pricing.html`, `support.html` |
| `rgba(18,10,20,.26)` | 1 | `portfolios.html` |
| `rgba(206,182,214,.6)` | 1 | `aijm-combined.html` |
| `rgba(225,229,138,.18)` | 1 | `quiz.html` |
| `rgba(225,229,138,.8)` | 1 | `aijm-combined.html` |
| `rgba(247,238,220,.09)` | 1 | `quiz.html` |
| `rgba(247,238,220,.11)` | 1 | `quiz.html` |
| `rgba(247,238,220,.2)` | 1 | `quiz.html` |
| `rgba(247,238,220,.22)` | 1 | `sign-in.html` |
| `rgba(247,238,220,.55)` | 1 | `quiz.html` |
| `rgba(247,238,220,.72)` | 1 | `quiz.html` |
| `rgba(247,238,220,.74)` | 1 | `quiz.html` |
| `rgba(247,238,220,.78)` | 1 | `portfolios.html` |
| `rgba(45,26,48,.32)` | 1 | `pricing.html` |
| `rgba(45,26,48,.38)` | 1 | `portfolios.html` |
| `rgba(45,26,48,.42)` | 1 | `pricing.html` |
| `rgba(45,26,48,.75)` | 1 | `quiz.html` |

### 1.5 Shadows (67 distinct `box-shadow` / `text-shadow` values)

| Shadow | Count | Files |
|---|---:|---|
| `0 3px 0 rgba(0,0,0,.35)` | 44 | shell + 14 pages |
| `0 14px 30px -10px rgba(0,0,0,.5)` | 30 | shell + 14 pages |
| `0 30px 60px -30px rgba(0,0,0,.55)` | 29 | shell + 14 pages |
| `0 4px 0 rgba(0,0,0,.35)` | 29 | shell + 14 pages |
| `inset 0 0 0 1px var(--ink)` | 19 | shell + 14 pages |
| `0 0 0 .25cqw rgba(255,255,255,.65)` | 15 | shell + 14 pages |
| `0 0 0 .35cqw var(--yellow)` | 15 | shell + 14 pages |
| `0 0 0 1px var(--ink)` | 15 | shell + 14 pages |
| `0 1.2cqw 2cqw -1cqw rgba(0,0,0,.7),inset 0 -.4cqw 0 rgba(0,0,0,.12)` | 15 | shell + 14 pages |
| `0 1.4cqw 3cqw -1cqw rgba(0,0,0,.6)` | 15 | shell + 14 pages |
| `0 1.6cqw 2cqw -1.2cqw rgba(0,0,0,.7)` | 15 | shell + 14 pages |
| `0 10px 24px -16px rgba(45,26,48,.5)` | 15 | shell + 14 pages |
| `0 1px 0 rgba(45,26,48,.06),0 50px 90px -40px rgba(45,26,48,.55)` | 15 | shell + 14 pages |
| `0 1px 0 rgba(45,26,48,.14)` | 15 | shell + 14 pages |
| `0 1px 0 rgba(45,26,48,.15)` | 15 | shell + 14 pages |
| `0 20px 40px -14px rgba(0,0,0,.6)` | 15 | shell + 14 pages |
| `0 20px 40px -18px rgba(0,0,0,.8)` | 15 | shell + 14 pages |
| `0 2cqw 3cqw -1cqw rgba(0,0,0,.6)` | 15 | shell + 14 pages |
| `0 2cqw 4cqw -1cqw rgba(0,0,0,.6)` | 15 | shell + 14 pages |
| `0 2cqw 8cqw 2cqw rgba(247,226,180,.25)` | 15 | shell + 14 pages |
| `0 30px 60px -30px rgba(45,26,48,.45)` | 15 | shell + 14 pages |
| `0 30px 60px -40px rgba(45,26,48,.45)` | 15 | shell + 14 pages |
| `0 3px 0 rgba(45,26,48,.14)` | 15 | shell + 14 pages |
| `0 3px 0 rgba(45,26,48,.15)` | 15 | shell + 14 pages |
| `0 5px 0 rgba(45,26,48,.14)` | 15 | shell + 14 pages |
| `0 60px 100px -50px rgba(45,26,48,.6)` | 15 | shell + 14 pages |
| `0 60px 120px -60px rgba(0,0,0,.9)` | 15 | shell + 14 pages |
| `0 6px 0 rgba(45,26,48,.15)` | 15 | shell + 14 pages |
| `inset -.5cqw 0 0 rgba(0,0,0,.12),0 .3cqw .6cqw rgba(0,0,0,.35)` | 15 | shell + 14 pages |
| `inset 0 -2px 0 var(--yellow)` | 15 | shell + 14 pages |
| `inset 0 0 0 .3cqw #1a1a1a` | 15 | shell + 14 pages |
| `inset 0 0 0 11px var(--yellow),0 8px 20px rgba(0,0,0,.4)` | 15 | shell + 14 pages |
| `inset 0 0 0 1px #050405,0 10px 24px -8px rgba(0,0,0,.6)` | 15 | shell + 14 pages |
| `inset 0 0 0 1px #050405,inset 0 0 0 6px #17151a,inset 0 0 0 7px #070607,0 60px 120px -30px rgba(0,0,0,.8)` | 15 | shell + 14 pages |
| `inset 0 0 0 1px rgba(0,0,0,.25)` | 15 | shell + 14 pages |
| `inset 0 0 0 4px var(--paper),inset 0 0 0 5px var(--mauve)` | 15 | shell + 14 pages |
| `inset 0 2cqw 3cqw -1cqw rgba(0,0,0,.55)` | 15 | shell + 14 pages |
| `0 30px 60px -30px rgba(0,0,0,.7)` | 14 | 14 pages (excl. `portfolio-public.html`) |
| `0 4px 0 rgba(0,0,0,.5)` | 14 | 14 pages (excl. `portfolio-public.html`) |
| `0 5px 0 rgba(0,0,0,.35)` | 14 | 14 pages (excl. `portfolio-public.html`) |
| `0 0 0 1px rgba(0,0,0,.2)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 10px 24px rgba(0,0,0,.14)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 14px 30px rgba(0,0,0,.14)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 14px 30px rgba(0,0,0,.3)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 14px 40px rgba(0,0,0,.18)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 18px 40px rgba(0,0,0,.2)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 1px 6px rgba(0,0,0,.45)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 1px 6px rgba(0,0,0,.5)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 20px 50px rgba(0,0,0,.35)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 24px 50px rgba(0,0,0,.28)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 24px 60px rgba(0,0,0,.35)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 30px 80px rgba(0,0,0,.5)` | 3 | `aijm-combined.html`, `portfolio-public.html` |
| `0 0 0 1.5px var(--line)` | 2 | `aijm-combined.html` |
| `0 0 0 2.5px var(--ink)` | 2 | `aijm-combined.html` |
| `0 0 0 2px var(--ink)` | 2 | `aijm-combined.html` |
| `0 10px 30px rgba(0,0,0,.35)` | 2 | `aijm-combined.html` |
| `0 1px 3px rgba(0,0,0,.5)` | 2 | `aijm-combined.html` |
| `0 30px 80px rgba(0,0,0,.45)` | 2 | `aijm-combined.html` |
| `0 6px 14px rgba(0,0,0,.2)` | 2 | `aijm-combined.html` |
| `inset 0 0 0 1.5px var(--ink)` | 2 | `aijm-combined.html` |
| `none` | 2 | `aijm-combined.html` |
| `0 0 0 4px rgba(225,229,138,.18)` | 1 | `quiz.html` |
| `0 16px 34px rgba(0,0,0,.35)` | 1 | `portfolios.html` |
| `0 18px 40px -26px rgba(45,26,48,.38)` | 1 | `portfolios.html` |
| `0 24px 50px -28px rgba(45,26,48,.42)` | 1 | `pricing.html` |
| `inset 0 0 0 1px rgba(0,0,0,.18)` | 1 | `portfolios.html` |
| `inset 0 0 0 1px var(--lavender)` | 1 | `quiz.html` |

### 1.6 Icon Styles Currently in Use

| Style / Mechanism | Count | Files | Notes |
|---|---:|---|---|
| Hugeicons CDN font (`<span class="hgi-stroke hgi-*">`) | 379 | all 16 files | External font stylesheet; rendered at mixed sizes (`14px`, `15px`, `16px`, `18px`, `20px`, `22px`) instead of a local `assets/icons.svg` sprite (`16px` / `20px` / `24px`, `stroke-width: 1.5`). |
| CSS `::before` icon glyph (`content: "\4908"`) | 16 | shell + 14 pages | `.ws .cl li::before` (15 files) and `.plist li::before` (`pricing.html`). |
| Inline decorative/artwork `<svg>` | 7 | `aijm-combined.html`, `portfolio-public.html` | Vinyl disc rings, curved label `<textPath>`, turntable tonearms (2), and fallback QR SVG. |

---

## 2. Where the Same Component Looks Different Across Pages

- **Buttons (6 variants):**
  - Home `.cta`: `min-height: 52px` (`60px` in `.close-ctas`, `32px` in `.nav`), `999px` radius, `17px` (`19px`/`13px`), hover `scale(1.04)`.
  - Home `.hbtn`: `min-height: 46px`, **`4px` radius** (rectangular), `1.5px` border, `15px`.
  - Workspace `.ws .btn`: `min-height: 44px` (`.btn-sm` `36px`), `999px` radius, `14.5px` (`13.5px`), active `scale(.96)`.
  - Public Portfolio `.pfb`: `min-height: 46px`, `999px` radius, hover `translateY(-2px)`.
  - Wallet `.wbtn`: `min-height: 40px` (`44px` in modal), **`12px` radius**, hardcoded `#111` / `#fff` / `#ddd`.
  - Job save `.save` (`9px 14px` pill) vs `.savebtn` (dot + pill border).
- **Cards (7 variants):**
  - Home `.hcard`: **`8px` radius**, borderless, heavy shadow `0 30px 60px -30px rgba(0,0,0,.55)`.
  - Tool card `.tc`: **`18px` radius**, `6px` colored top border, hard ledge shadow `0 4px 0`, hover `translateY(-4px)`.
  - Workspace `.ws .card`: **`18px` radius**, `1px solid var(--line)`, flat (or `#1b0f1e` on `.on-dark`).
  - Sub-cards: `.rcard` & `dashboard.html` `.tile`/`.sideb a` (**`14px`**), `pricing.html`/ `support.html` `.cred-item`/`.faq-item` (**`16px`**), `portfolios.html` `.pcard` (`18px` + `0 18px 40px -26px`), `.pf .tile` (**`22px`**).
- **Inputs / Selects / Textareas (5 variants):**
  - Home `.hsearch input`: `46px` height, **`4px` radius**, `1px` border, `--cream` fill.
  - Workspace `.ws` inputs: `44px` height, **`12px` radius** (`10px` in subpanels), `1.5px` border.
  - `sign-in.html` `.ivfield input`: **`14px` radius** on dark stage.
  - `support.html` `.sp-fld` inputs: `46px` height, **`12px` radius**, `--cream` fill.
  - Studio `#studioSrc` inputs: `40px` height, **`10px` radius**.
- **Tabs & Pills (3 variants):**
  - `.home-view .pill` (`46px` height, `0 20px` pad, `15px`) vs `.ws .pill` (`44px` height, `0 18px` pad, `14.5px`), both with `0 3px 0` hard ledge + JS ripple, vs Studio `.ptabs`/`.seg` flat segmented bars (`34px`–`38px`).
- **Badges & Chips (4 variants):**
  - `.status` (`12px` dot pill) vs `.pf-badge`/`.pfbadge` (`10.5px`–`13px` uppercase/normal) vs Home `.chips span` (**off-palette blue `#e8eef8` / `#24427a`**) vs `.credits`/`.pcred`/`.cred-cost` (`11.5px`–`13px` yellow pills).
- **Section & Page Headings:**
  - Page `<h1>` varies across Home `.mega` (`clamp(52px,9.4vw,150px)`), `.tool-head h1` (`clamp(34px,4vw,56px)`), `sign-in.html` (`clamp(30px,4vw,44px)`), and `all-tools.html` (`clamp(40px,6vw,84px)`).
  - Section `<h2>` varies across `.hs-title` (`clamp(40px,4.7vw,76px)`), `pricing.html` (`clamp(28px,3.2vw,40px)`), `support.html` (`clamp(26px,3vw,38px)`), `privacy.html`/`terms.html` (`clamp(22px,2.4vw,28px)`), and `.sec-h` (`22px`).

---

## 3. "AI Look" Problems Found (Section 7)

1. **Gradients, glowing blobs & glassmorphism:** `.hero-glow` lavender radial blob; `.s-hero` & `.s-close` radial stage gradients; `.pf-photo` 3-stop pastel gradient; 8 synthetic `ART` gradients in Studio, `portfolio-public.html`, and `portfolios.html` thumbnails; `backdrop-filter: blur(18px/12px/6px)` on `.nav`, `.pf-nav`, and `.ovl`.
2. **Gradient-clipped text:** `.count` in `aijm-combined.html` uses `linear-gradient(180deg, var(--cream) 30%, var(--lavender))` with `-webkit-background-clip: text`.
3. **Sparkle decoration:** `hgi-sparkles` used in `pages/quiz.html` options and fallback.
4. **Stacked cards & heavy/3D shadows:** Diffused `50px`–`120px` shadows mixed with `0 3px 0` / `0 4px 0` 3D bottom ledges; card-inside-card nesting in `#viewInterview` (`.card.iv-main` → `.qcard` / `.voicebox` / `.feedback`), `dashboard.html` (`.card.pad` → `.tile`), `profile.html`, and `linkedin.html`.
5. **Clashing neighboring radii:** Home `#side-a` stacks `999px` `.pill` above `8px` `.hcard` containing `4px` inputs/buttons; workspace mixes `4px`, `8px`, `10px`, `12px`, `14px`, `16px`, `18px`, and `22px`.
6. **Icon sizing & delivery:** External icon-font at 6 arbitrary font sizes instead of a single local `assets/icons.svg` Stroke Rounded sprite at `16px` / `20px` / `24px`.
7. **Centered everything:** Story scenes on `aijm-combined.html` and `sign-in.html` center-stack text and CTAs instead of left-aligned 12-col / 4-col grid blocks.
8. **Bouncy / scaling hover effects:** Spring `cubic-bezier(.3,.7,.4,1.5)`, `scale(1.04)` on `.cta`, `translateY(-4px)` on `.tc`, `translateY(-2px)` + shadow growth on `.pill`, polaroid/genre tilt-scale, and JS pointerdown `.rip` spans.
9. **Generic copy flagged for review (not edited):**
   - `aijm-combined.html`: *"The job market was built around jobs. We’re rebuilding it around people."*
   - `aijm-combined.html`: *"Your next chapter starts here."*
   - `#studioSrc` & `portfolio-public.html`: *"building the next generation job platform for the AI driven market... human centred innovation"*.

---

## 4. Planned Icon Mapping Table (Old → `assets/icons.svg` Stroke Rounded)

| Context / Old Icon | Hugeicons Name | `assets/icons.svg` Symbol | Size |
|---|---|---|---|
| Sidebar collapse (`M15 6l-6 6 6 6`) | `arrow-left-01` | `#arrow-left-01` | `20px` |
| Sidebar: Home | `home-01` | `#home-01` | `20px` |
| Sidebar / Cards: Find jobs | `job-search` | `#job-search` | `20px` / `24px` |
| Sidebar / Cards: CV & letters / Improve CV | `file-edit` | `#file-edit` | `20px` / `24px` |
| Cards: Tailor to a job | `target-02` | `#target-02` | `24px` |
| Cards: Cover letters / Networking | `mail-01` | `#mail-01` | `24px` |
| Sidebar / Cards: Applications | `check-list` | `#check-list` | `20px` / `24px` |
| Sidebar / Cards: Interview prep | `bubble-chat` | `#bubble-chat` | `20px` / `24px` |
| Sidebar / Cards: Offer & salary | `dollar-circle` | `#dollar-circle` | `20px` / `24px` |
| Sidebar / Cards: Profile | `user` | `#user` | `20px` / `24px` |
| Sidebar / Cards / Social: LinkedIn | `linkedin-01` | `#linkedin-01` | `20px` / `24px` |
| Sidebar / Cards: Portfolio Studio | `album-02` | `#album-02` | `20px` / `24px` |
| Cards: Portfolios gallery | `image-01` | `#image-01` | `24px` |
| Sidebar / Cards / Studio: Courses / Educator | `mortarboard-02` | `#mortarboard-02` | `20px` / `24px` |
| Sidebar / Cards: Career news | `news` | `#news` | `20px` / `24px` |
| Sidebar / Cards: Find my next step | `help-circle` | `#help-circle` | `20px` / `24px` |
| Mobile menu button | `menu-01` | `#menu-01` | `20px` |
| Back / Previous / Rail left (`←`) | `arrow-left-02` | `#arrow-left-02` | `20px` |
| Next / Open / View / Rail right (`→`) | `arrow-right-02` | `#arrow-right-02` | `20px` |
| Inline link chevron (`›`) | `arrow-right-01` | `#arrow-right-01` | `16px` |
| Jump down (`↓`) | `arrow-down-02` | `#arrow-down-02` | `16px` |
| Reorder up / down (`▲` / `▼`) | `arrow-up-01` / `arrow-down-01` | `#arrow-up-01` / `#arrow-down-01` | `16px` |
| External posting (`ICON_OUT`) | `link-square-02` | `#link-square-02` | `16px` |
| Listen / Read aloud | `volume-high` | `#volume-high` | `20px` |
| Voice start / stop | `mic-01` / `stop` | `#mic-01` / `#stop` | `20px` |
| Add / FAQ toggle (`+`) | `add-01` | `#add-01` | `20px` |
| Upload file / CV | `upload-04` | `#upload-04` | `20px` |
| Check / Match (`✓`) | `tick-02` | `#tick-02` | `16px` |
| Missing gap (`–`) | `minus-sign` | `#minus-sign` | `16px` |
| Unchecked step (`○`) | `circle` | `#circle` | `16px` |
| Contrast warning (`!`) | `alert-02` | `#alert-02` | `16px` |
| Close / Remove (`×`) | `cancel-01` | `#cancel-01` | `16px` / `20px` |
| Sign in: Google | `google` | `#google` | `20px` |
| Studio categories | `code`, `stethoscope`, `paint-board`, `wrench-01`, `camera-01`, `chart-line-data-01` | `#code`, `#stethoscope`, `#paint-board`, `#wrench-01`, `#camera-01`, `#chart-line-data-01` | `24px` |
| Portfolio play / Instagram / TikTok | `play`, `instagram`, `tiktok` | `#play`, `#instagram`, `#tiktok` | `16px` / `20px` |
| Support topics: Credits / Privacy | `credit-card`, `shield-01` | `#credit-card`, `#shield-01` | `24px` |
| Quiz options (replacing `sparkles`) | `compass-01`, `laptop`, `clock-01`, `calendar-03`, `hourglass`, `user-group`, `inbox`, `file-02`, `grid-table`, `checkmark-circle-02` | matching `#id`s | `20px` |
