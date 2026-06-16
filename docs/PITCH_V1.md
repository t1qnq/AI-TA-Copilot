# AI TA Copilot - Pitch V1

> Status: Draft V1
> Rule for this version: khong dung traction gia lap. Moi con so deu phai thuoc mot trong ba nhom: Fact, Assumption, hoac To Validate.

---

## Pitch Memo

### 1. The Problem

Trung tam luyen thi khong thieu giao vien gioi hay noi dung hoc. Van de nam o lop van hanh: TA khong the theo sat tung hoc vien khi lop hoc va group chat phinh to.

Moi ngay, TA phai doc tin nhan, tra loi cau hoi lap lai, nho deadline, tom tat buoi hoc, nhac bai va doan xem ai dang tut lai. Hoc vien thi hay vang 1-2 buoi, quay lai thay qua nhieu tin nhan cu, bo qua noi dung quan trong va dan mat ket noi voi lop.

Cau hoi quan trong nhat cua Head of TA/Ops moi sang la:

> Hom nay ai dang am tham tut lai va can duoc TA nhan tin truoc?

Hien tai, cau hoi nay thuong duoc tra loi bang cam tinh va doc chat thu cong, nen can thiep thuong den muon.

### 2. The Insight

Gia tri that cua AI trong lop hoc khong phai la "chatbot tra loi moi thu". Gia tri that la bien cac tin hieu roi rac thanh mot he thong uu tien hanh dong cho TA.

Neu chi dung Zalo/Telegram, trung tam co noi dung chat nhung khong co du lop behavior signal va workflow de AI chay ambient. Neu tu build platform, san pham co the do nhung tin hieu nhu: lan cuoi active, so tin chua doc, quiz score, recap da doc/chua doc, deadline bi miss, va lich su TA da can thiep.

Insight cua AI TA Copilot:

> TA khong can them mot chatbot. TA can mot lop "attention routing" noi ro ai can duoc cham soc, vi sao, va nen nhan gi tiep theo.

### 3. The Solution

AI TA Copilot la web chat platform kem TA Dashboard cho trung tam luyen thi.

San pham gom bon workflow chinh:

- **At-Risk Dashboard:** danh sach hoc vien can chu y, kem ly do nhu inactive, tin hieu chat, diem quiz thap, miss deadline.
- **Smart Follow-up:** AI tao ban nhap tin nhan ca nhan hoa, TA duyet/sua/gui.
- **Recap Workflow:** AI tao tom tat bai hoc va deadline, TA duyet roi gui/pin vao lop.
- **Quiz Workflow:** TA tao quiz tu recap/bai giang, gui vao chat, hoc vien lam bai, TA xem ket qua.

Nguyen tac san pham: AI khong thay TA. AI loc tin hieu, tao ban nhap, va de TA quyet dinh cuoi cung.

### 4. Current Product Status

Fact tu repo A20 hien tai:

- Da co React chat UI va TA Dashboard.
- Da co tab at-risk, recap, announcement, quiz, action logs va AI settings.
- Da co NestJS backend cho auth, spaces, rooms, messages, files, notifications va module TA.
- Da co Python/FastAPI AI service cho chat agent, PDF/RAG, quiz generation va at-risk analysis.
- Da co database/migration cho summary queue, at-risk snapshots, TA action logs va quiz workflow.

V1 demo co the show:

1. TA mo dashboard.
2. Xem danh sach hoc vien at-risk.
3. Mo context cua mot hoc vien.
4. Tao smart message de follow-up.
5. Tao recap tu noi dung bai hoc/slide.
6. Tao quiz tu recap va xem ket qua.

### 5. Target Customer

Beachhead: trung tam luyen thi IELTS/SAT/CFA co nhieu lop online va doi ngu TA van hanh thu cong.

Buyer:

- Head of TA
- Operations Manager
- Founder/Director cua trung tam

End users:

- TA: can biet ai can cham soc truoc.
- Hoc vien: can bat kip bai hoc khi vang/biet minh can lam gi tiep theo.

### 6. Why Now

Ba dieu lam thoi diem nay hop ly:

- **AI cost/latency dang tot hon:** LLM nhanh va re hon giup recap, draft message, quiz generation co the chay trong workflow hang ngay.
- **EdTech can toi uu van hanh:** CAC tang va canh tranh cao khien retention quan trong hon viec chi do them lead moi.
- **Owned platform tao du lieu rieng:** Zalo/Telegram khong du API de lam behavior intelligence sau; web chat rieng giup do va kich hoat AI dung luc.

Nguon thi truong tham khao can tiep tuc verify:

- Austrade/Vietnam EdTech White Paper 2024: Vietnam co khoang 750 cong ty EdTech va online learning market dang tang truong.
- IMARC uoc tinh Vietnam edtech market khoang US$1.1B nam 2025 va co the dat US$3.2B nam 2034.

### 7. Business Model - Draft

Mo hinh de test trong pilot:

- Pilot: mien phi hoac phi thap cho 2-3 lop de lay data va feedback.
- Paid pilot: tinh phi theo trung tam/lop, chua chot gia.
- Sau pilot: SaaS B2B theo workspace, dua tren so lop, so hoc vien va muc do AI usage.

Khong dua LTV/CAC vao pitch V1 nhu traction. Chi dung financial model de tinh nguoc pricing sau khi co WTP that.

### 8. Validation Plan

Muc tieu pilot khong phai chung minh "AI thay TA". Muc tieu la do xem AI co giup TA phat hien som va hanh dong nhanh hon khong.

Metrics can do:

- **Time to intervention:** tu luc hoc vien co tin hieu at-risk den luc TA nhan tin.
- **At-risk follow-up rate:** bao nhieu alert duoc TA xu ly trong 24h.
- **TA approve rate:** bao nhieu draft AI duoc gui ma khong can sua nhieu.
- **Summarizer adoption:** bao nhieu hoc vien/TA dung recap hang tuan.
- **Quiz completion:** bao nhieu hoc vien lam quiz sau recap.
- **Student reply rate:** hoc vien co phan hoi sau smart follow-up khong.

Muc tieu pilot de xuat, can xem lai sau khi co baseline:

- 30-40% hoc vien active dung recap/summarizer trong tuan dau.
- >50% alert at-risk duoc TA xu ly trong 24h.
- >60% draft recap/follow-up duoc TA chap nhan voi sua it.

### 9. Moat Hypothesis

Moat khong nam o viec "co chatbot". Moat nam o workflow va du lieu hanh vi da duoc label boi TA.

Ba lop phong thu:

- **Workflow lock-in:** TA quen bat dau ngay bang dashboard "ai can follow-up".
- **Behavior data:** lich su ai at-risk, TA da lam gi, hoc vien co phan hoi khong.
- **Knowledge base cua tung trung tam:** recap, slide, quiz, FAQ, cach TA sua output AI.

Day moi la gia thuyet moat, chua phai ket qua da chung minh.

### 10. The Ask

Trong giai doan nay, ask hop ly khong phai la seed round.

Ask V1:

- 1 trung tam pilot voi 2-3 lop.
- Quyen dung data lop hoc that trong 4-8 tuan.
- 1 Head of TA lam champion noi bo.
- Weekly feedback session voi TA.
- Dong y do cac metric: adoption, approval, follow-up, reply, retention proxy.

Closing:

> AI TA Copilot giup trung tam nhin thay nhung hoc vien dang im lang truoc khi ho roi khoi lop. Chung toi da co prototype; viec tiep theo la pilot de chung minh rang phat hien som va follow-up dung luc co tao ROI that hay khong.

---

## Twitter Pitch

### Version 1 - 280 Characters

AI TA Copilot giup trung tam luyen thi tra loi cau hoi moi sang: ai dang am tham tut lai va can TA nhan tin truoc? San pham gom chat platform + TA dashboard + recap + quiz + at-risk alerts. Da co prototype; can pilot 2-3 lop de do adoption, approval va follow-up rate.

### Version 2 - Sharper

TA khong can them chatbot. Ho can biet ai can duoc cham soc truoc. AI TA Copilot bien chat lop hoc thanh dashboard at-risk, recap, quiz va smart follow-up. V1 da co prototype; buoc tiep theo la pilot 4-8 tuan de kiem chung time-to-intervention va TA approval rate.

### 45-60 Second Script

Chao anh chi, em la Quang tu AI TA Copilot.

Van de cua trung tam luyen thi khong phai la thieu giao vien hay thieu noi dung. Van de la khi lop co nhieu hoc vien, TA khong the biet ai dang am tham tut lai. Hoc vien vang 1-2 buoi, quay lai thay qua nhieu tin nhan, bo lo deadline, roi dan mat ket noi voi lop.

AI TA Copilot la web chat platform kem TA Dashboard. Moi sang, TA mo dashboard va thay danh sach hoc vien can follow-up, ly do tai sao, va ban nhap tin nhan AI de co the sua roi gui. San pham cung co recap bai hoc va tao quiz tu recap de hoc vien bat kip nhanh hon.

Chung em khong claim AI thay TA. Chung em dung AI de loc tin hieu va giup TA hanh dong som hon. Hien tai da co prototype trong A20. Dieu chung em can tiep theo la pilot 2-3 lop trong 4-8 tuan de do: hoc vien co dung recap khong, TA co duyet draft khong, va alert at-risk co giup follow-up nhanh hon khong.

Neu pilot chung minh duoc dieu do, AI TA Copilot co the tro thanh lop van hanh giu chan hoc vien cho cac trung tam luyen thi.

