import os
import time
# Install SDK:  pip install 'volcengine-python-sdk[ark]'
from volcenginesdkarkruntime import Ark 

client = Ark(
    base_url=os.getenv('ARK_BASE_URL', 'https://ark.cn-beijing.volces.com/api/v3'),
    api_key=os.getenv('ARK_API_KEY'),
)

if __name__ == "__main__":
    print("----- create request -----")
    create_result = client.content_generation.tasks.create(
        model="ep-20260413172319-xqvgk",
        content=[
            {
                "text": "【整体描述】写实室内场景，15秒，竖屏9:16，悬疑紧张氛围.【分镜描述】0-3秒：近景侧面固定，化妆台靠窗场景，玛拉@图片4 穿整齐白裙子站在画面右侧，臂弯搭着衣物，站在化妆台旁看向镜头左侧，脸上挂着一成不变的笑容.3-7秒：保持侧面视角，画面左侧露出穿红色裙子的哈泽尔@图片3，两人面对面站立，中间留有距离，哈泽尔表情僵硬，身体轻微发抖.7-15秒：镜头从侧面近景缓缓拉远，完整展现两人在化妆台窗边的对峙站位，定格在两人反差表情的画面.【声音说明】安静环境，轻微背景环境音，突出紧张感",
                "type": "text"
            },
            {
                "image_url": {
                    "url": "https://xiaoyunlongtestbucket1.tos-cn-beijing.volces.com/upload/20260425_212752/6dabac15-28c7-4eca-946f-ab8c9c134dd0.png"
                },
                "role": "reference_image",
                "type": "image_url"
            },
            {
                "image_url": {
                    "url": "https://xiaoyunlongtestbucket1.tos-cn-beijing.volces.com/upload/20260425_212818/016a44a4-0c92-458c-b867-61d5e6d7ff30.png"
                },
                "role": "reference_image",
                "type": "image_url"
            },
            {
                "image_url": {
                    "url": "asset://asset-20260425211251-6rsww"
                },
                "role": "reference_image",
                "type": "image_url"
            },
            {
                "image_url": {
                    "url": "asset://asset-20260425211308-qqkb9"
                },
                "role": "reference_image",
                "type": "image_url"
            },
        ],
        duration=15,
        generate_audio=True,
        ratio="9:16",
        resolution="720p",
        return_last_frame=False,
        watermark=False
    )
    print(create_result)
    print("----- polling task status -----")
    task_id = create_result.id
    while True:
        get_result = client.content_generation.tasks.get(task_id=task_id)
        status = get_result.status
        if status == "succeeded":
            print("----- task succeeded -----")
            print(get_result)
            break
        elif status == "failed":
            print("----- task failed -----")
            print(f"Error: {get_result.error}")
            break
        else:
            print(f"Current status: {status}, Retrying after 30 seconds...")
            time.sleep(30)