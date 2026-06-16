Hướng dẫn push từng phần lên HF space (phục vụ giai đoạn phát triển)

Chỉ push từ nhánh prod, sau khi merge main vào prod

Đẩy UI (ui-and-core/ui → hf-ui):
git subtree push --prefix=ui-and-core/ui hf-ui main  
                                                                                                                                  
Đẩy Core (ui-and-core/core → hf-core):                                                                                           
git subtree push --prefix=ui-and-core/core hf-core main                                                                           

Đẩy API (src/ → hf-api):
git subtree push --prefix=src hf-api main