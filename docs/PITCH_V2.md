# AI TA Copilot - Pitch V2

> Trang thai: Ban V2 viet lai bang tieng Viet de dua vao AI phan bien.
> Audience: Head of TA / Ops Manager / mentor seed-stage danh gia kha nang pilot.
> Nguyen tac: khong dung traction gia lap. Moi con so trong ban nay la fact ve san pham hien co, pham vi pilot de xuat, hoac metric can validate.

---

## Pitch Memo

### 1. THE PROBLEM

Trong mot lop luyen thi online co 50+ hoc vien, cau hoi kho nhat cua TA khong phai la:

> AI co tra loi duoc tin nhan nay khong?

Cau hoi that su la:

> Hom nay ai can duoc TA nhan tin truoc, va vi sao?

Hien tai, trung tam da co chat lop, slide, bai tap, quiz va recap. Nhung cac tin hieu quan trong lai nam rai rac: hoc vien vang hoc, khong doc recap, bo quiz, miss deadline, hoac im lang nhieu ngay trong group chat. TA thuong chi thay tung dau hieu rieng le, khong thay duoc pattern.

Ket qua la TA bi keo vao viec doc chat thu cong va phan ung muon. Hoc vien dang tut lai thuong chi duoc phat hien khi da qua diem can thiep tot nhat.

Van de cot loi khong phai la thieu noi dung. Van de la thieu mot he thong uu tien su chu y cua TA.

### 2. THE INSIGHT

TA khong can them mot chatbot tra loi moi thu.

TA can mot action queue: danh sach ro rang cho biet ai can duoc cham soc truoc, vi sao, va nen lam gi tiep theo.

OpenAI co the tao recap, quiz, hoac ban nhap tin nhan. Nhung mot chatbot rieng le khong nam trong workflow cua trung tam. No khong biet hoc vien nao da duoc TA follow-up, ai da bo qua recap gan nhat, ai vua lam quiz diem thap, hay intervention nao tung co tac dung.

Insight cua AI TA Copilot:

> AI khong nen thay TA. AI nen loc tin hieu, sap xep uu tien, tao ban nhap, va de TA quyet dinh cuoi cung.

Khi do, AI khong con la mot cong cu phu. No tro thanh lop dieu phoi van hanh moi ngay cho doi ngu TA.

### 3. THE SOLUTION

AI TA Copilot bien chat lop hoc thanh dashboard hanh dong cho TA.

Moi sang, TA mo dashboard va thay:

- **Hoc vien at-risk:** ai dang can chu y va ly do cu the.
- **Smart follow-up:** AI tao ban nhap tin nhan ca nhan hoa, TA duyet/sua/gui.
- **Recap workflow:** AI tom tat bai hoc, deadline va noi dung quan trong de TA duyet.
- **Quiz workflow:** TA tao quiz ngan tu recap de kiem tra ai da hieu bai, ai can ho tro them.

Man hinh dau tien cua san pham khong phai la mot o chat AI. Man hinh dau tien la danh sach hoc vien va hanh dong can lam.

Nguyen tac san pham:

> AI de xuat. TA kiem soat.

### 4. WHY NOW

Ba dieu lam thoi diem nay hop ly:

- **LLM da du nhanh va re hon:** recap, quiz va draft message co the chay trong workflow hang ngay thay vi chi la demo thu nghiem.
- **Trung tam luyen thi can giu hoc vien tot hon:** khi viec mua lead moi ngay cang kho, retention va cham soc hoc vien tro thanh bai toan van hanh quan trong.
- **Platform rieng tao du lieu hanh vi ma Zalo/Telegram khong co san:** read state, quiz attempt, recap usage, deadline status va lich su TA follow-up co the duoc do va dua vao dashboard.

Day khong phai la pitch "AI dang hot". Day la pitch ve viec AI da du kha thi de chay trong cong viec hang ngay cua TA.

### 5. TRACTION / PROOF

Ban V2 khong claim san pham da co PMF, paying pilot, doanh thu tiet kiem, model F1, hay RCT lift.

Nhung co ba nhom bang chung co the dung:

**1. Product proof**

Repo hien tai da co prototype gom:

- React chat UI va cac man hinh TA.
- NestJS backend voi module TA.
- FastAPI/Python AI services cho RAG, quiz generation va at-risk analysis.
- Demo path co the show: mo TA dashboard, xem hoc vien at-risk, tao follow-up draft, duyet recap, tao quiz va xem tuong tac quiz.

**2. Validation design**

Pilot de xuat co pham vi ro:

- 1 trung tam luyen thi.
- 2-3 lop online.
- Moi lop target 50+ hoc vien.
- 4-8 tuan su dung that.

**3. Pilot metrics can validate**

Trong pilot, chung ta can do:

- Bao nhieu at-risk alert duoc TA xu ly trong 24h.
- Bao nhieu AI draft duoc TA chap nhan voi sua it.
- Time-to-intervention truoc va sau khi co dashboard.
- Hoc vien co phan hoi sau follow-up khong.
- Recap va quiz co duoc dung deu khong.

Nguong thanh cong tam thoi:

- It nhat 50% at-risk alerts duoc xu ly trong 24h.
- It nhat 60% AI drafts duoc TA chap nhan voi sua it.
- Time-to-intervention giam so voi baseline thu cong cua trung tam.

Neu cac so nay khong dat trong lop that, san pham chua nen claim PMF.

### 6. THE ASK

Ask hien tai khong phai la goi von Seed.

Ask dung hon la:

- 1 design partner la trung tam luyen thi co lop online.
- 2-3 lop pilot trong 4-8 tuan.
- 1 Head of TA hoac Ops Manager lam champion noi bo.
- Quyen dung du lieu lop hoc da an danh de do tin hieu hanh vi.
- Weekly feedback 30 phut voi TA.
- Dong y do cac metric: adoption, approval rate, 24h follow-up rate, student reply rate va time-to-intervention.

Muc tieu cua pilot la chung minh mot dieu rat cu the:

> AI TA Copilot co giup TA phat hien hoc vien can cham soc som hon va hanh dong nhanh hon ma van giu con nguoi trong vong quyet dinh hay khong?

Neu cau tra loi la co, buoc tiep theo moi la paid pilot va seed-ready narrative.

---

## Twitter Pitch

AI TA Copilot giup trung tam luyen thi biet ai can TA nhan tin truoc moi sang. Chat lop tro thanh action queue: at-risk, recap, quiz, draft follow-up. Da co prototype; can 1 design partner, 2-3 lop, 4-8 tuan de do ROI.

Character count: 219.

---

## Script 45-60 Giay

Chao anh chi, em la Quang tu AI TA Copilot.

Trong lop luyen thi online 50+ hoc vien, TA khong thieu viec; ho thieu mot cach biet ai can duoc nhan tin truoc. Hoc vien vang, bo quiz, khong doc recap hoac im lang trong chat thuong chi duoc phat hien khi da muon.

Insight cua tui em: TA khong can them chatbot. TA can mot action queue. AI TA Copilot bien chat lop thanh dashboard: ai at-risk, vi sao, va nen nhan gi. AI soan nhap; TA duyet, sua, gui.

Diem khac biet la san pham chay trong workflow lop hoc, nen hoc tu hanh vi, lich su follow-up va playbook rieng cua trung tam. ChatGPT roi rac khong co vong lap do.

Tui em da co prototype. Ask la 1 design partner, 2-3 lop, 4-8 tuan de do approval rate, follow-up trong 24h va time-to-intervention.

---

## Self-Eval Theo Day19

- **8-second hook:** co lop 50+ hoc vien va cau hoi moi sang cua TA.
- **Insight:** AI la attention routing/action queue, khong phai chatbot thay TA.
- **So cu the:** 50+ hoc vien, 1 design partner, 2-3 lop, 4-8 tuan, 50% alert xu ly trong 24h, 60% draft approval.
- **OpenAI threat:** OpenAI co the generate noi dung, nhung khong co workflow lop hoc, lich su TA can thiep va behavior loop cua tung trung tam.
- **Ask:** cu the ve ai, bao nhieu lop, bao lau, can du lieu gi, do metric nao.
- **Script:** khoang 145 tu, co the doc trong 45-60 giay.
- **Audience:** phu hop design partner / mentor seed-stage, chua phu hop Series A hoac investor pitch can traction that.

---

## Ghi Chu De Dua AI Phan Bien

Nhung diem can AI phan bien manh:

1. Hook 8 giay da du gay chu y chua?
2. Insight "TA can action queue, khong can chatbot" co that su non-obvious khong?
3. Neu OpenAI/Google them workflow education, moat nay co con dung khong?
4. Cac pilot target 50% va 60% co nghe hop ly hay van giong so tu nghi?
5. Weakest line trong pitch la cau nao?

