# AI TA Copilot - Pitch V4

> Trang thai: Ban V4 sau AI VC critique lan 2.
> Audience: Head of TA / Ops Manager design partner.
> Nguyen tac: day la value pilot pitch, khong phai seed pitch. Khong dung baseline churn, LTV, ROI gia lap; tat ca so tien phai lay tu du lieu cua design partner.

---

## Pitch Memo

### 1. THE PROBLEM

Hoc vien sap roi lop thuong khong bao truoc. Ho im lang.

Trong mot lop online 50+ hoc vien, dau hieu rui ro khong nam o mot tin nhan lon. No nam o chuoi hanh vi nho: vang hoc, bo quiz, khong doc recap, cham deadline, it phan hoi hon binh thuong. Neu TA phat hien pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

Day la van de tien that, khong chi la van de cham soc hoc vien:

> Gia tri that cua pilot = so hoc vien giu lai them x hoc phi/LTV con lai cua tung hoc vien.

Vi vay, AI TA Copilot khong pitch "giup TA ban ron bot ban ron". Pilot chi co y nghia neu no lam giam churn/drop-off hoac tang week-4 retention du de tao ROI do duoc.

### 2. THE INSIGHT

Tin hieu churn manh nhat khong phai la "hoc vien hoi gi".

Tin hieu manh hon la:

> Im lang kem theo giam hieu suat.

Khong phai hoc vien im lang nao cung dang rui ro. Mot hoc vien im lang nhung van di hoc, lam quiz tot, doc recap va nop bai dung han thi khong can TA can thiep.

AI TA Copilot chi uu tien khi silence di kem decline:

- im lang + vang hoc;
- im lang + bo quiz;
- im lang + khong doc recap;
- im lang + cham deadline;
- im lang + tung duoc follow-up nhung khong phan hoi.

Day la wedge khac voi chatbot giao duc thong thuong. Chatbot phan ung voi cau hoi. AI TA Copilot tim nhung hoc vien khong con dat cau hoi nua.

### 3. THE SOLUTION

AI TA Copilot la early-warning dashboard cho doi ngu TA.

Moi sang, dashboard tra loi 4 cau hoi:

1. Ai dang co nguy co roi lop?
2. Ly do rui ro la gi?
3. Can thiep nao nen thu truoc?
4. Sau can thiep, hoc vien co quay lai hanh vi hoc tap khong?

San pham co 3 lop:

- **Signal layer:** gom tin hieu attendance, recap read state, quiz attempt, deadline, chat activity va TA follow-up log.
- **Risk layer:** xep hang hoc vien theo silence + decline, tranh spam TA bang hoc vien im lang nhung van hoc tot.
- **Intervention layer:** de xuat hanh dong, tao draft, va ghi lai ket qua can thiep de hoc tu lan sau.

AI chi de xuat. TA van duyet, sua, gui va gan nhan ket qua.

### 4. WHY NOW

Ba ly do khien bai toan nay nen duoc test ngay:

- **Du lieu hanh vi da ton tai nhung chua duoc dung:** trung tam da co chat, quiz, recap, attendance va deadline, nhung chua gom chung thanh he thong can thiep som.
- **LLM da du re de lam workflow layer:** AI co the tom tat ly do rui ro, soan draft va phan loai intervention ma khong can build full data team tu ngay dau.
- **Retention co the quy doi thanh tien:** neu trung tam cung cap baseline churn va hoc phi/LTV con lai, ROI cua pilot co the tinh duoc bang tien, khong phai cam giac.

Cong thuc ROI cua pilot:

> Value created = (hoc vien giu lai them so voi baseline) x (hoc phi/LTV con lai)

> ROI = value created / chi phi pilot

Chua co baseline that thi chua noi ROI that.

### 5. TRACTION / PROOF

Chua claim paying pilot, churn reduction, doanh thu saved, model F1 hay PMF.

Bang chung hien co:

- Da co prototype: React chat UI, TA screens, NestJS TA module, FastAPI/Python AI services cho RAG, quiz generation va at-risk analysis.
- Demo path co the show: TA dashboard -> risk reason -> follow-up draft -> TA approval -> recap -> quiz -> intervention log.
- Da co ro cau hoi pilot can tra loi: he thong co tao value bang retention/drop-off improvement khong?

**Pilot measurement table**

| Metric | Baseline can lay tu trung tam | Target pilot | Value logic |
|---|---|---|---|
| Month-1 churn / week-4 retention | Trung binh 1-3 cohort gan nhat | Cai thien 20% relative | So hoc vien giu lai them x hoc phi/LTV con lai |
| Time-to-intervention | So ngay tu tin hieu rui ro den TA follow-up hien tai | Giam 50% | Can thiep som hon de tang co hoi hoc vien quay lai |
| 24h follow-up rate | Ty le case rui ro duoc xu ly trong 24h hien tai | Tang len muc TA thay kha thi | Leading indicator, khong phai ROI cuoi |
| Intervention outcome | Reply, doc recap, lam quiz, nop bai, quay lai lop | Tang so voi baseline | Chung minh follow-up co tac dong that |

**Moat hypothesis**

Moat khong phai UI, draft message, hay "co AI".

Moat can xay la intervention model hoc tu nhieu trung tam:

> Mot global model hoc tren intervention outcomes da an danh; moi trung tam co tuning rieng, nhung pattern hieu qua duoc chia se nguoc lai cho toan he thong.

Neu co 50 trung tam, model co the hoc cac pattern pho quat: loai hoc vien nao, tin hieu nao, can thiep nao, thoi diem nao co kha nang keo hoc vien quay lai. Day la thu OpenAI co the copy UI nhung khong co ngay neu khong co intervention loop.

Hien tai day van la hypothesis. Pilot dau tien phai bat dau tao intervention dataset, khong duoc claim moat da ton tai.

### 6. THE ASK

Ask la value pilot, khong phai R&D chung chung.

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

Neu khong dat, chung toi khong xin paid pilot. Trung tam giu toan bo report, benchmark va intervention log da sinh ra trong qua trinh test.

---

## Twitter Pitch

Hoc vien sap roi lop thuong im lang kem giam hieu suat. AI TA Copilot bien vang hoc, bo quiz, khong doc recap thanh churn-risk dashboard cho TA. Can 1 design partner, 2-3 lop, 4-8 tuan de do: churn/retention lift, time-to-intervention va ROI theo baseline that.

Character count: 261.

---

## Script 45-60 Giay

Chao anh chi, em la Quang tu AI TA Copilot.

Hoc vien sap roi lop thuong khong hoi gi. Ho im lang kem giam hieu suat: vang hoc, bo quiz, khong doc recap, cham deadline. Neu TA thay pattern nay sau 5-7 ngay, trung tam da mat co hoi can thiep som.

AI TA Copilot la early-warning dashboard cho TA. Moi sang, he thong tra loi: ai dang rui ro, vi sao, nen can thiep gi, va sau can thiep hoc vien co quay lai khong. AI de xuat; TA van duyet va gan nhan ket qua.

Moat can xay khong phai UI. Do la intervention model hoc tu outcomes da an danh tren nhieu trung tam: pattern nao gap intervention nao thi hoc vien quay lai.

Ask cua tui em la 1 value pilot: 2-3 lop, 4-8 tuan, co baseline churn/retention va hoc phi con lai. Thanh cong neu can thiep nhanh hon 50%, retention proxy cai thien 20% relative, va value created lon hon chi phi pilot.

---

## Self-Eval Theo Day19

- **8-second hook:** mo bang "hoc vien sap roi lop thuong im lang kem giam hieu suat".
- **Insight:** khong phai silence chung chung, ma silence + decline moi la churn signal.
- **So cu the:** 50+ hoc vien/lop, 2-3 lop, 4-8 tuan, 50% faster intervention, 20% relative retention/drop-off improvement.
- **ROI:** khong bịa dollar value; bat design partner cung cap baseline churn va hoc phi/LTV con lai de tinh.
- **OpenAI threat:** moat can xay la global intervention model tren outcomes an danh across trung tam, khong phai UI hay message drafting.
- **Ask:** value pilot co baseline, target, value logic va dieu kien thanh cong.
- **Audience:** dung cho design partner; chua phai seed pitch.

---

## Ghi Chu Cho Ban Tiep Theo

V4 da accept cac diem chinh cua critique lan 2:

- Them business-case framing va ROI formula.
- Sua insight thanh "silence + decline", tranh false positives voi hoc vien im lang nhung hoc tot.
- Sua moat thanh global intervention model hoc tren outcomes an danh across trung tam.
- Them bang baseline-target-value.
- Doi ask thanh value pilot, khong phai R&D mo ho.

Rui ro con lai:

- Chua co baseline that nen chua co dollar ROI that.
- Chua co intervention dataset nen moat moi la hypothesis.
- Can tra loi "why us" bang evidence that tu founder/user access, khong nen tu bia.
