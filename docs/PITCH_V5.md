# AI TA Copilot - Pitch V5

> Trang thai: Ban V5 sau AI VC critique lan 3.
> Audience: Head of TA / Ops Manager design partner.
> Positioning: pre-pilot value application. Chua pitch seed. Muc tieu duy nhat la lay 1 pilot co baseline, target va ROI that.

---

## Pitch Memo

### 1. THE PROBLEM

Hoc vien sap roi lop thuong khong noi "em sap nghi". Ho im lang kem giam hieu suat.

Trong lop online 50+ hoc vien, pattern rui ro thuong la: vang hoc, bo quiz, khong doc recap, cham deadline, it phan hoi hon binh thuong. Neu TA thay pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

Day la bai toan tien that:

> Value at risk = so hoc vien co nguy co roi lop x hoc phi/LTV con lai.

> Value created = so hoc vien giu lai them so voi baseline x hoc phi/LTV con lai.

AI TA Copilot khong xin pilot de "test AI cho vui". Pilot chi dang lam neu trung tam dong y do churn/retention baseline, hoc phi con lai, va ROI sau 4-8 tuan.

### 2. THE INSIGHT

Tin hieu khong nam o mot event rieng le. Tin hieu nam o pattern.

Silence alone is noise. Mot hoc vien im lang nhung van di hoc, lam quiz tot, doc recap va nop bai dung han khong can TA can thiep.

Tin hieu can test la:

> Silence + decline = churn-risk hypothesis.

AI TA Copilot se khong gia dinh san pattern nao la dung. Pilot dung de test cac gia thuyet nhu:

- im lang + vang hoc;
- im lang + diem quiz giam;
- im lang + toc do lam quiz cham hon;
- im lang + khong doc recap;
- im lang + cham deadline;
- im lang + follow-up truoc do khong co reply.

Sau pilot, cau hoi khong phai "AI co viet tin nhan hay khong?". Cau hoi la:

> Pattern nao that su du bao churn va intervention nao that su keo hoc vien quay lai?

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

Pilot khong nham chung minh moat. Pilot nham chung minh value.

Moat chi bat dau sau khi co nhieu intervention outcomes tu nhieu trung tam.

### 5. TRACTION / PROOF

Chua claim paying pilot, churn reduction, doanh thu saved, model F1 hay PMF.

Bang chung hien co:

- Da co prototype: React chat UI, TA screens, NestJS TA module, FastAPI/Python AI services cho RAG, quiz generation va at-risk analysis.
- Demo path co the show: TA dashboard -> risk reason -> follow-up draft -> TA approval -> recap -> quiz -> intervention log.
- Da co pilot design de kiem tra value bang baseline va ROI.

**Pilot measurement table**

| Metric | Baseline can lay tu trung tam | Target pilot | Value logic |
|---|---|---|---|
| Month-1 churn / week-4 retention | Trung binh 1-3 cohort gan nhat | Cai thien 20% relative | Hoc vien giu lai them x hoc phi/LTV con lai |
| Time-to-intervention | So ngay tu tin hieu rui ro den TA follow-up hien tai | Giam 50% | Can thiep som hon de tang co hoi hoc vien quay lai |
| 24h follow-up rate | Ty le case rui ro duoc xu ly trong 24h hien tai | Tang so voi baseline | Leading indicator, khong phai ROI cuoi |
| Intervention outcome | Reply, doc recap, lam quiz, nop bai, quay lai lop | Tang so voi baseline | Chung minh follow-up co tac dong that |

**Moat roadmap, khong phai claim hien tai**

- Sau 1 pilot: chung minh ROI cho 1 trung tam.
- Sau 3 pilots: co du intervention outcomes de biet signal nao dang du bao churn tot nhat.
- Sau 10 trung tam: bat dau training global intervention model tren outcomes da an danh, co local tuning cho tung trung tam.
- Sau 50 trung tam: moi trung tam moi lam model tot hon cho toan he thong.

Hom nay, moat chua ton tai. Viec can lam truoc la lay pilot co ROI that.

### 6. THE ASK

Ask la 1 value pilot co dieu kien do luong ro.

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

Neu khong dat, chung toi khong xin paid pilot. Trung tam giu toan bo report, benchmark va intervention log. Chung toi dung ket qua de sua signal model hoac doi wedge.

---

## Twitter Pitch

Hoc vien sap roi lop thuong im lang kem giam hieu suat. AI TA Copilot bien tin hieu vang hoc, bo quiz, khong doc recap thanh early-warning dashboard cho TA. Can 1 design partner, 2-3 lop, 4-8 tuan de do churn/retention lift va ROI theo baseline that.

Character count: 250.

---

## Script 45-60 Giay

Chao anh chi, em la Quang tu AI TA Copilot.

Hoc vien sap roi lop thuong khong noi "em sap nghi". Ho im lang kem giam hieu suat: vang hoc, bo quiz, khong doc recap, cham deadline. Neu TA thay pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

AI TA Copilot la early-warning dashboard cho TA. Moi sang, he thong tra loi: ai dang rui ro, vi sao, nen can thiep gi, va sau can thiep hoc vien co quay lai khong.

Pilot nay khong nham chung minh moat. Pilot nham chung minh ROI: churn/retention baseline la gi, can thiep som co giu lai them hoc vien khong, va value created co lon hon chi phi pilot khong.

Ask cua tui em la 1 design partner: 2-3 lop trong 4-8 tuan, co baseline churn/retention va hoc phi con lai. Thanh cong neu can thiep nhanh hon 50%, retention proxy cai thien 20% relative, va ROI duong.

---

## Self-Eval Theo Day19

- **8-second hook:** mo bang "hoc vien sap roi lop thuong im lang kem giam hieu suat".
- **Insight:** silence + decline la hypothesis can test, khong phai truth claim.
- **So cu the:** 50+ hoc vien/lop, 2-3 lop, 4-8 tuan, 50% faster intervention, 20% relative retention/drop-off improvement.
- **ROI:** bat design partner cung cap baseline churn/retention va hoc phi/LTV con lai; khong bịa dollar value.
- **OpenAI threat:** khong claim moat hien tai; moat roadmap bat dau sau nhieu pilots va intervention outcomes an danh.
- **Ask:** value pilot co baseline, target, value logic va dieu kien thanh cong.
- **Audience:** dung cho design partner; chua phai seed pitch.

---

## What Is Still Missing Before Seed

Truoc khi pitch investor, can co:

1. 1 pilot that voi churn/retention baseline va post-pilot result.
2. ROI bang tien: value created / pilot cost.
3. Evidence "why us": founder access, workflow expertise, exclusive partnership, hoac toc do pilot thuc te.
4. Path to 100 trung tam: kenh ban, CAC, ACV/LTV, payback.
5. It nhat 1 proof point cho cross-center intervention learning.
