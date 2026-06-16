# AI TA Copilot - Pitch V7 Simulated

> Trang thai: Ban V7 co so lieu gia lap de luyen pitch va AI phan bien.
> Audience: Head of TA / Ops Manager design partner.
> Canh bao: cac so lieu trong ban nay la **SIMULATED / FOR MODELING ONLY**. Khong gui cho trung tam nhu claim that neu chua thay bang so thuc.

---

## Simulated Assumptions

Nhung so duoi day duoc tao de co mot ban pitch day du logic ROI. Chua phai traction that.

| Hang muc | So gia lap | Cach dung |
|---|---:|---|
| Internal demo | Manual 5 ngay -> dashboard 2 ngay | Proof anchor gia lap cho time-to-intervention |
| Time-to-intervention reduction | 60% | Gia lap tu internal demo |
| Customer discovery mini-sample | n=4 Head of TA/Ops | Gia lap de test narrative |
| Baseline follow-up trong 24h | 35% cases | Gia lap tu interview |
| Lop pilot | 3 lop x 50 hoc vien = 150 hoc vien | Pham vi pilot mau |
| Baseline month-1 churn | 20% | 30/150 hoc vien roi lop |
| Target month-1 churn | 16% | Giam 20% relative, giu lai them 6 hoc vien |
| Hoc phi/LTV con lai | 3,000,000 VND / hoc vien | Gia lap de tinh ROI |
| Value created | 6 x 3,000,000 = 18,000,000 VND | Gia tri giu lai them |
| Pilot cost | 3,000,000 VND / thang | Phi pilot gia lap |
| ROI | 6x | 18,000,000 / 3,000,000 |

Rule khi dung:

- Trong ban luyen pitch: co the noi cac so nay nhu "simulation".
- Khi gui trung tam: doi thanh "vi du minh hoa" hoac thay bang baseline that cua trung tam.
- Khi pitch investor: khong duoc dung cac so nay nhu traction.

---

## Pitch Memo

### 1. THE PROBLEM

Hoc vien sap roi lop thuong khong noi "em sap nghi". Ho im lang kem giam hieu suat.

Trong lop online 50+ hoc vien, pattern rui ro thuong la: vang hoc, bo quiz, khong doc recap, cham deadline, it phan hoi hon binh thuong. Neu TA thay pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

Day la bai toan tien that. Gia lap voi 3 lop pilot, moi lop 50 hoc vien:

- Tong 150 hoc vien.
- Baseline month-1 churn gia lap: 20%, tuc 30 hoc vien roi lop.
- Neu AI TA Copilot giam churn xuong 16%, trung tam giu lai them 6 hoc vien.
- Neu hoc phi/LTV con lai trung binh la 3,000,000 VND/hoc vien, value created = 18,000,000 VND.
- Neu pilot cost la 3,000,000 VND/thang, ROI gia lap = 6x.

Day la simulation de minh hoa cach tinh. Pilot that se dung baseline va hoc phi/LTV cua trung tam.

### 2. THE INSIGHT

Tin hieu khong nam o mot event rieng le. Tin hieu nam o pattern.

Silence alone is noise. Mot hoc vien im lang nhung van di hoc, lam quiz tot, doc recap va nop bai dung han khong can TA can thiep.

Tin hieu can test la:

> Silence + decline = churn-risk hypothesis.

AI TA Copilot test cac gia thuyet nhu:

- im lang + vang hoc;
- im lang + diem quiz giam;
- im lang + toc do lam quiz cham hon;
- im lang + khong doc recap;
- im lang + cham deadline;
- im lang + follow-up truoc do khong co reply.

Sau pilot, cau hoi quan trong khong phai "AI co viet tin nhan hay khong?". Cau hoi la:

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

Simulation noi tren cho thay neu giu lai them 6/150 hoc vien, ROI co the dat 6x voi gia dinh phi pilot 3,000,000 VND/thang.

### 5. PROOF / PILOT DESIGN

Chua claim paying pilot, churn reduction, doanh thu saved, model F1 hay PMF.

Bang chung hien co:

- Da co prototype: React chat UI, TA screens, NestJS TA module, FastAPI/Python AI services cho RAG, quiz generation va at-risk analysis.
- Demo path co the show: TA dashboard -> risk reason -> follow-up draft -> TA approval -> recap -> quiz -> intervention log.
- Da co simulation ROI va pilot design de test bang baseline that.

**Proof anchor gia lap**

- Internal demo simulated: manual 5 ngay -> dashboard 2 ngay, giam 60% time-to-intervention.
- Customer discovery simulated: n=4 Head of TA/Ops, baseline follow-up trong 24h khoang 35% cases.

**Pilot measurement table**

| Metric | Baseline simulated | Target pilot simulated | Value logic |
|---|---:|---:|---|
| Month-1 churn | 20% | 16% | Giu lai them 6 hoc vien / 150 hoc vien |
| Time-to-intervention | 5 ngay | 2 ngay | Giam 60%, can thiep som hon |
| 24h follow-up rate | 35% | 60% | Tang ty le case rui ro duoc cham trong 24h |
| Value created | 0 | 18,000,000 VND | 6 hoc vien x 3,000,000 VND |
| ROI | 1x baseline | 6x | 18,000,000 / 3,000,000 |

**Risk reversal cho design partner**

- Pilot mien phi hoac phi tuong trung trong 4-8 tuan.
- Trung tam so huu raw data, baseline report va pilot report.
- AI TA Copilot chi duoc dung du lieu da an danh/de-identified cho aggregate learning neu trung tam dong y bang van ban.
- Neu khong tao ROI duong theo cong thuc da thong nhat, chung toi khong xin paid pilot.

### 6. THE ASK

Chung toi can 1 design partner thoa 5 dieu kien:

- Co 2-3 lop online, moi lop target 50+ hoc vien.
- Co baseline month-1 churn hoac week-4 retention cua 1-3 cohort gan nhat.
- Co hoc phi/LTV con lai trung binh de tinh value created.
- Co Head of TA/Ops Manager lam champion noi bo.
- Cho phep dung du lieu da an danh: attendance, recap, quiz, deadline, chat activity va TA follow-up log.

Pilot keo dai 4-8 tuan.

Pilot thanh cong neu:

- Time-to-intervention giam toi thieu 50% so voi baseline.
- Month-1 churn / week-4 retention proxy cai thien 20% relative so voi baseline cua trung tam.
- Value created lon hon chi phi pilot theo cong thuc ROI da thong nhat tu dau.

Neu anh/chị quan tam, chung toi co the setup 30-minute discovery call trong tuan nay de chot baseline, pilot scope va success criteria. Anh/chị co lich trong ngay nao?

---

## Twitter Pitch

Hoc vien sap roi lop thuong im lang kem giam hieu suat. AI TA Copilot bien vang hoc, bo quiz, khong doc recap thanh early-warning dashboard. Simulation: 150 hoc vien, churn 20% -> 16%, giu lai 6 hoc vien = 18M VND value. Can 1 design partner de validate bang data that.

Character count: 269.

---

## Script 45-60 Giay

Chao anh chi, em la Quang tu AI TA Copilot.

Hoc vien sap roi lop thuong khong noi "em sap nghi". Ho im lang kem giam hieu suat: vang hoc, bo quiz, khong doc recap, cham deadline. Neu TA thay pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

AI TA Copilot la early-warning dashboard cho TA. Moi sang, he thong tra loi: ai dang rui ro, vi sao, nen can thiep gi, va sau can thiep hoc vien co quay lai khong.

De minh hoa ROI: voi 150 hoc vien, neu baseline churn 20% va pilot giam xuong 16%, trung tam giu lai them 6 hoc vien. Neu hoc phi con lai la 3 trieu/hoc vien, value created la 18 trieu.

Chung em xin 1 pilot low-risk: 2-3 lop trong 4-8 tuan, trung tam giu raw data va report. Muc tieu la validate cac so nay bang baseline that cua trung tam.

---

## Why Us - Draft

Chua co founder advantage duoc xac minh, nen khong claim "tung la Head of TA" hay "co exclusive partnership".

Why-us hien tai nen noi khi bi hoi:

> Diem khac cua chung toi la da co prototype end-to-end va tap trung rat hep vao workflow TA retention, khong phai LMS tong quat. Loi the ban dau la toc do hoc tu pilot: trong 4-8 tuan, chung toi co the di tu dashboard -> intervention log -> ROI report cho mot trung tam.

Can thay bang evidence that sau khi co:

- demo video;
- internal demo result;
- customer discovery quotes;
- design partner letter/email;
- founder domain access neu co.

---

## Outreach Checklist

Truoc khi gui trung tam that:

- [ ] Thay "SIMULATED" bang data that hoac ghi ro day la vi du minh hoa.
- [ ] Quay demo video 2-3 phut.
- [ ] Dien link demo video.
- [ ] Co it nhat 1 proof anchor that.
- [ ] Chot CTA: 30-minute discovery call.
