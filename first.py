import streamlit as st

# 页面配置
st.set_page_config(page_title="视频中心")

# 视频数据

video_arr = [

    {

        'url': 'https://www.w3schools.com/html/movie.mp4',

        'title': '还珠格格第一部-第1集'

    },

    {

        'url': 'https://media.w3.org/2010/05/sintel/trailer.mp4',

        'title': '还珠格格第一部-第2集'

    },

    {

        'url': 'https://www.w3schools.com/html/movie.mp4',

        'title': '还珠格格第一部-第3集'

    }

]

# 初始化会话状态

if 'ind' not in st.session_state:

    st.session_state['ind'] = 0

# 渲染视频标题和播放组件

st.title(video_arr[st.session_state['ind']]['title'])

video_container = st.video(video_arr[st.session_state['ind']]['url'])
# 定义切换视频函数

def playVideo(e):

    st.session_state['ind'] = e

# 创建与视频等宽的按钮行：用列布局适配视频宽度，按钮拉伸填充列

video_col = st.columns(len(video_arr))  # 根据视频数量创建对应列数

for idx, col in enumerate(video_col):

    with col:

        # use_container_width=True 让按钮填充列宽度，实现与视频等宽分布

        st.button(

            f'第{idx + 1}集',

            on_click=playVideo,

            args=(idx,),

            use_container_width=True

        )
