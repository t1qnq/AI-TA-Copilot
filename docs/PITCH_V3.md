# AI TA Copilot - Pitch V3

> Trang thai: Ban V3 sau AI VC critique.
> Audience: Head of TA / Ops Manager design partner, dong thoi du de mentor seed-stage danh gia.
> Nguyen tac: khong claim traction gia lap. Cac so trong ban nay la pilot hypothesis, success threshold, hoac fact ve prototype hien co.

---

## Pitch Memo

### 1. THE PROBLEM

Trung tam luyen thi khong mat hoc vien vi thieu noi dung. Ho mat hoc vien vi phat hien qua muon.

Trong lop online 50+ hoc vien, nhung hoc vien rui ro nhat thuong khong tao them viec cho TA. Ho im lang: vang hoc, bo quiz, khong doc recap, cham nop bai, roi bien mat khoi chat. Tung tin hieu rieng le trong co ve nho. Nhung khi ghep lai, do la dau hieu churn.

Hien tai, Head of TA thuong chi thay pattern nay sau khi da qua diem can thiep tot nhat. Luc do trung tam khong chi mat mot hoc vien; ho mat hoc phi con lai, upsell tiep theo, referral, va ca do tin cay cua lop.

Cau hoi dung khong phai:

> TA co tra loi tin nhan nhanh hon khong?

Cau hoi dung la:

> Ai dang co nguy co roi lop, va TA can can thiep truoc khi qua muon nhu the nao?

### 2. THE INSIGHT

Insight cua AI TA Copilot:

> Tin hieu churn manh nhat khong nam o cau hoi cua hoc vien. No nam o su im lang lap lai tren nhieu hanh vi.

Phan lon AI education tools phan ung khi hoc vien hoi mot cau hoi. Nhung hoc vien sap roi lop thuong khong hoi gi ca. Ho chi vang, bo qua recap, khong lam quiz, hoac cham phan hoi.

Vi vay, san pham that su khong phai la chatbot va cung khong phai la message-draft tool. San pham that su la he thong gom cac tin hieu roi rac thanh mot churn-risk action queue cho TA.

Draft message chi la UI cua recommendation. Gia tri nam o viec he thong biet ai can duoc cham truoc, vi sao, va can thiep nao co kha nang hieu qua.

### 3. THE SOLUTION

AI TA Copilot la early-warning system cho doi ngu TA cua trung tam luyen thi.

San pham thu thap va gom cac tin hieu trong workflow lop hoc:

- Vang hoc hoac inactive.
- Khong doc recap.
- Bo quiz hoac lam quiz diem thap.
- Cham nop bai / miss deadline.
- Im lang trong chat nhieu ngay.
- Lich su TA da follow-up va hoc vien co phan hoi hay khong.

Tu do, dashboard tra loi 3 cau hoi moi sang:

1. Ai dang at-risk?
2. Vi sao he thong nghi nguoi do dang at-risk?
3. TA nen lam gi tiep theo?

AI chi de xuat va tao ban nhap. TA van la nguoi duyet, sua, gui va gan nhan ket qua can thiep.

### 4. WHY NOW

Ba thay doi lam bai toan nay kha thi luc nay:

- **Lop hoc da co dau vet so:** chat, recap, quiz, deadline va attendance deu tao behavioral signals, nhung chua duoc gom thanh workflow can thiep.
- **LLM du re de chay trong van hanh hang ngay:** AI co the tom tat, phan loai ly do at-risk, va soan intervention draft ma khong can build mot doi ngu data lon ngay tu dau.
- **Retention la bai toan tien that:** gia tri kinh te cua pilot co the tinh truc tiep bang cong thuc:

> Gia tri giu lai = so hoc vien khong roi lop x hoc phi/LTV con lai.

Day khong phai la "AI dang hot". Day la co hoi bien du lieu hanh vi bi bo quen thanh can thiep som co the do ROI.

### 5. TRACTION / PROOF

Chua claim PMF, paying pilot, model F1, churn reduction hay doanh thu saved.

Nhung V3 co mot pilot hypothesis ro hon:

> Neu AI TA Copilot giam time-to-intervention va cai thien month-1 retention/drop-off proxy, trung tam co ly do tra tien.

**Product proof hien co**

- Da co React chat UI va cac man hinh TA.
- Da co NestJS backend voi module TA.
- Da co FastAPI/Python AI services cho RAG, quiz generation va at-risk analysis.
- Demo path co the show: TA dashboard -> hoc vien at-risk -> ly do -> follow-up draft -> recap -> quiz -> ket qua tuong tac.

**North Star metric**

- Month-1 churn / week-4 active retention cua lop pilot.

**Leading metrics**

- Time-to-intervention: tu luc hoc vien co tin hieu rui ro den luc TA can thiep.
- 24h follow-up rate: ty le at-risk cases duoc xu ly trong 24h.
- Intervention outcome: hoc vien co reply, doc recap, lam quiz, nop bai, hoac quay lai lop sau follow-up khong.

**Pilot success threshold**

Pilot thanh cong neu trong 4-8 tuan:

- Time-to-intervention giam it nhat 50% so voi baseline thu cong cua trung tam.
- Week-4 active retention hoac month-1 churn proxy cai thien it nhat 20% relative so voi baseline gan nhat cua trung tam.
- TA chap nhan tiep tuc dung dashboard sau pilot vi no giup quyet dinh can thiep nhanh hon, khong chi vi AI viet tin nhan hay.

Neu khong dat cac nguong nay, chung ta khong goi do la PMF; chung ta quay lai sua model risk-scoring hoac thay doi wedge.

### 6. THE ASK

Ask hien tai la mot design partner co du du lieu de do outcome, khong chi feedback.

Cu the:

- 1 trung tam luyen thi co lop online va co the chia se baseline churn/drop-off.
- 2-3 lop pilot, moi lop target 50+ hoc vien.
- 4-8 tuan su dung that.
- 1 Head of TA/Ops Manager lam champion noi bo.
- Quyen dung du lieu da an danh: attendance, recap read state, quiz attempt, deadline, chat activity va TA follow-up log.
- Weekly 30 phut de review false positive, false negative va intervention outcome.

Commit cua pilot:

> Pilot se tra loi mot cau hoi: AI TA Copilot co giam duoc time-to-intervention va cai thien retention/drop-off proxy du de tao ROI cho trung tam hay khong?

Neu co, buoc tiep theo la paid pilot. Neu khong, chung ta khong ban tiep bang narrative AI; chung ta sua hoac dung.

---

## Twitter Pitch

Hoc vien sap roi lop thuong khong hoi gi; ho im lang. AI TA Copilot gom tin hieu vang hoc, bo quiz, khong doc recap thanh churn-risk action queue cho TA. Da co prototype; can 1 design partner, 2-3 lop, 4-8 tuan de do retention lift va time-to-intervention.

Character count: 256.

---

## Script 45-60 Giay

Chao anh chi, em la Quang tu AI TA Copilot.

Hoc vien sap roi lop thuong khong hoi gi. Ho im lang: vang hoc, bo quiz, khong doc recap, cham nop bai. Trung tam khong thieu noi dung; Head of TA phat hien pattern nay qua muon.

Insight cua tui em la: silence across behaviors is the churn signal. AI TA Copilot gom tin hieu roi rac thanh dashboard moi sang: ai at-risk, vi sao, va can thiep nao nen thu. AI soan nhap; TA duyet va gan nhan ket qua.

Khac voi chatbot, moat can xay la intervention data: pattern nao gap intervention nao thi hoc vien quay lai. OpenAI co the build UI; ho khong co du lieu can thiep cua tung trung tam.

Tui em da co prototype. Ask la 1 design partner, 2-3 lop trong 4-8 tuan de do time-to-intervention va retention/drop-off proxy. Thanh cong neu can thiep nhanh hon 50% va retention proxy cai thien 20% relative so voi baseline.

---

## Self-Eval Theo Day19

- **8-second hook:** mo bang "hoc vien sap roi lop thuong khong hoi gi; ho im lang".
- **Insight:** pattern across silence/behavior is the churn signal, khong chi "AI workflow not chatbot".
- **So cu the:** 50+ hoc vien, 1 design partner, 2-3 lop, 4-8 tuan, 50% faster intervention, 20% relative retention/drop-off improvement.
- **OpenAI threat:** UI va generation khong phai moat; moat phai la proprietary intervention outcomes theo tung trung tam.
- **Ask:** yeu cau baseline churn/drop-off, du lieu hanh vi an danh, champion noi bo, weekly review.
- **Script:** khoang 160 tu, co the doc trong 50-60 giay tuy toc do.
- **Audience:** dung cho design partner va mentor seed-stage; chua claim seed-ready traction.

---

## Ghi Chu Cho Ban Tiep Theo

V3 manh hon V2 vi da chuyen:

- tu adoption metrics sang outcome metrics;
- tu "action queue" chung chung sang "silence across behaviors is churn signal";
- tu workflow moat sang intervention-data moat;
- tu threshold mo ho sang success threshold co baseline.

Rui ro con lai:

- Chua co baseline churn/drop-off that.
- Chua co proprietary intervention dataset.
- 20% relative retention/drop-off improvement la pilot hypothesis, can design partner xac nhan co hop ly khong.
