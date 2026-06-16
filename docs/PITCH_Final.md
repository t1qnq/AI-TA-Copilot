# AI TA Copilot - Pitch Final

## Pitch Memo

### 1. THE PROBLEM

Hoc vien sap roi lop thuong khong noi "em sap nghi". Ho im lang kem giam hieu suat.

Trong lop online 50+ hoc vien, pattern rui ro thuong la: vang hoc, bo quiz, khong doc recap, cham deadline, it phan hoi hon binh thuong. Neu TA thay pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

Day la bai toan tien that, va moi trung tam co the tinh bang so cua chinh minh:

> Value at risk = so hoc vien co nguy co roi lop x hoc phi/LTV con lai.

> Value created = so hoc vien giu lai them so voi baseline x hoc phi/LTV con lai.

Vi du cach tinh, khong phai claim: neu mot lop co 50 hoc vien, hoc phi/LTV con lai trung binh la P, va pilot giu lai them K hoc vien so voi baseline, value created = K x P.

Simulation de minh hoa: voi 3 lop x 50 hoc vien, baseline churn 20%, target 16%, hoc phi/LTV con lai 3,000,000 VND/hoc vien, pilot giu lai them 6 hoc vien va tao 18,000,000 VND value. So nay chua phai traction.

AI TA Copilot chi xin pilot neu trung tam dong y do baseline, target va ROI tu dau.

### 2. THE INSIGHT

Tin hieu khong nam o mot event rieng le. Tin hieu nam o pattern.

Silence alone is noise. Mot hoc vien im lang nhung van di hoc, lam quiz tot, doc recap va nop bai dung han khong can TA can thiep.

Tin hieu can test la:

> Silence + decline = churn-risk hypothesis.

Pilot se test nhieu gia thuyet, khong gia dinh san dap an:

- im lang + vang hoc;
- im lang + diem quiz giam;
- im lang + toc do lam quiz cham hon;
- im lang + khong doc recap;
- im lang + cham deadline;
- im lang + follow-up truoc do khong co reply.

Sau pilot, cau hoi quan trong la:

> Pattern nao that su du bao churn, va intervention nao that su keo hoc vien quay lai?

### 3. THE SOLUTION

AI TA Copilot la early-warning dashboard cho TA.

Moi sang, he thong tra loi 4 cau hoi:

1. Ai dang co nguy co roi lop?
2. Ly do rui ro la gi?
3. Can thiep nao nen thu truoc?
4. Sau can thiep, hoc vien co quay lai hanh vi hoc tap khong?

San pham co 3 lop:

- **Signal layer:** gom attendance, recap read state, quiz attempt, deadline, chat activity va TA follow-up log.
- **Risk layer:** xep hang hoc vien bang silence + decline, tranh spam TA bang hoc vien im lang nhung van hoc tot.
- **Intervention layer:** de xuat hanh dong, tao draft, va ghi lai outcome sau can thiep.

AI de xuat. TA kiem soat. Ket qua can thiep duoc gan nhan de biet lan sau nen lam gi tot hon.

### 4. WHY NOW

Ba ly do nen chay pilot ngay:

- **Du lieu hanh vi da co san:** trung tam da co chat, attendance, quiz, recap va deadline, nhung chua gom thanh early-warning workflow.
- **LLM du re de lam workflow layer:** AI co the tom tat ly do rui ro, soan draft va phan loai intervention ma khong can full data team ngay tu dau.
- **ROI co the do bang baseline cua chinh trung tam:** khong can tin vao benchmark chung. Trung tam chi can so sanh cohort pilot voi 1-3 cohort gan nhat.

Pilot nay khong ban mot "AI feature". Pilot ban mot cau hoi co the do:

> Can thiep som hon co giu lai them hoc vien va tao value lon hon chi phi pilot khong?

### 5. PROOF / PILOT DESIGN

Chua claim paying pilot, churn reduction, doanh thu saved, model F1 hay PMF.

Bang chung hien co:

- Da co prototype: React chat UI, TA screens, NestJS TA module, FastAPI/Python AI services cho RAG, quiz generation va at-risk analysis.
- Demo path co the show: TA dashboard -> risk reason -> follow-up draft -> TA approval -> recap -> quiz -> intervention log.
- Co pilot design de kiem tra value bang baseline va ROI.
- Proof anchor hien tai dang la simulation: manual 5 ngay -> dashboard 2 ngay; customer discovery n=4 voi follow-up baseline 3-5 ngay / 35% trong 24h. Can thay bang so that truoc khi gui.

**Pilot measurement table**

| Metric | Baseline can lay tu trung tam | Target pilot | Value logic |
|---|---|---|---|
| Month-1 churn / week-4 retention | Trung binh 1-3 cohort gan nhat | Cai thien 20% relative | Hoc vien giu lai them x hoc phi/LTV con lai |
| Time-to-intervention | So ngay tu tin hieu rui ro den TA follow-up hien tai | Giam 50% | Can thiep som hon de tang co hoi hoc vien quay lai |
| 24h follow-up rate | Ty le case rui ro duoc xu ly trong 24h hien tai | Tang so voi baseline | Leading indicator, khong phai ROI cuoi |
| Intervention outcome | Reply, doc recap, lam quiz, nop bai, quay lai lop | Tang so voi baseline | Chung minh follow-up co tac dong that |

**ROI simulation, khong phai claim**

| Input | Gia tri gia lap |
|---|---:|
| Lop pilot | 3 lop x 50 hoc vien = 150 hoc vien |
| Baseline month-1 churn | 20% = 30 hoc vien |
| Target month-1 churn | 16% = 24 hoc vien |
| Hoc vien giu lai them | 6 hoc vien |
| Hoc phi/LTV con lai | 3,000,000 VND / hoc vien |
| Value created | 18,000,000 VND |
| Pilot cost gia lap | 3,000,000 VND / thang |
| ROI gia lap | 6x |

**Risk reversal cho design partner**

- Pilot mien phi hoac phi tuong trung trong 4-8 tuan.
- Trung tam so huu raw data, baseline report va pilot report.
- AI TA Copilot chi duoc dung du lieu da an danh/de-identified cho aggregate learning neu trung tam dong y bang van ban.
- Neu khong tao ROI duong theo cong thuc da thong nhat, chung toi khong xin paid pilot.

**Why us - ban hien tai**

Chua claim founder tung la Head of TA hay co exclusive partnership.

Diem khac co the noi hien tai:

> Chung toi da co prototype end-to-end va tap trung rat hep vao workflow TA retention, khong phai LMS tong quat. Loi the ban dau la toc do hoc tu pilot: trong 4-8 tuan, chung toi co the di tu dashboard -> intervention log -> ROI report cho mot trung tam.

Can thay bang evidence that khi co founder access, customer quote, demo result, hoac email dong y pilot.

### 6. THE ASK

Chung toi can 1 design partner thoa 5 dieu kien:

- Co 2-3 lop online, moi lop target 50+ hoc vien.
- Co baseline month-1 churn hoac week-4 retention cua 1-3 cohort gan nhat.
- Co hoc phi/LTV con lai trung binh de tinh value created.
- Co Head of TA/Ops Manager lam champion noi bo.
- Cho phep dung du lieu da an danh: attendance, recap, quiz, deadline, chat activity va TA follow-up log.

Pilot keo dai 4-8 tuan.

Pilot thanh cong neu:

- Time-to-intervention giam 50% so voi baseline.
- Month-1 churn / week-4 retention proxy cai thien 20% relative so voi baseline cua trung tam.
- Value created lon hon chi phi pilot theo cong thuc ROI da thong nhat tu dau.

Neu thanh cong, buoc tiep theo la paid pilot. Neu khong thanh cong, trung tam van giu toan bo report va benchmark; chung toi dung ket qua de sua signal model hoac doi wedge.

Neu anh/chị quan tam, chung toi co the setup 30-minute discovery call trong tuan nay de chot baseline, pilot scope va success criteria. Anh/chị co lich trong ngay nao?

---

## Twitter Pitch

Hoc vien sap roi lop thuong im lang kem giam hieu suat. AI TA Copilot bien vang hoc, bo quiz, khong doc recap thanh early-warning dashboard cho TA. Can 1 design partner, 2-3 lop, 4-8 tuan, pilot mien phi/low-risk de do retention lift va ROI bang baseline that.

---

## Script 45-60 Giay

Chao anh chi, chung em la team 092 tu AI TA Copilot.

Hoc vien sap roi lop thuong khong noi "em sap nghi". Ho im lang kem giam hieu suat: vang hoc, bo quiz, khong doc recap, cham deadline. Neu TA thay pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

AI TA Copilot la early-warning dashboard cho TA. Moi sang, he thong tra loi: ai dang rui ro, vi sao, nen can thiep gi, va sau can thiep hoc vien co quay lai khong.

Simulation de minh hoa: 150 hoc vien, churn 20% -> 16%, giu lai them 6 hoc vien. Neu hoc phi con lai la 3 trieu/hoc vien, value created la 18 trieu. Day la vi du, khong phai traction.

Chung em de xuat pilot low-risk: 2-3 lop trong 4-8 tuan, trung tam giu raw data va report. Thanh cong neu can thiep nhanh hon 50%, retention proxy cai thien 20% relative, va value created lon hon chi phi pilot. Neu khong dat, chung em khong xin paid pilot.

---