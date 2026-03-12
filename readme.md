一.环境的安装以及项目的启动

1.创建conda环境
conda create -n py311-langchain1.0 python=3.11(python3.11版本的适配性更好)
conda activate py311-langchain1.0

2.切换到工作目录 
cd langchain

3.启动VSC
code .

二.安装langchain核心包
1.pip install langchain
(pip freeze > pypackage-langchain.txt 可以看安装的包)

2.pip install langchain-community
(pip freeze > pypackage-langchain-community.txt 可以看安装的包)

三.安装Ollama
1.安装Ollama：https://ollama.com/
2.下载模型：https://ollama.com/search
    1）聊天模型：ollama pull deepseek-r1:1.5b
                ollama pull llama3.2:3b
    2）嵌入模型  ollama pull nomic-embed-text
    查看： ollama list
3.安装 langchain-ollama
    pip install langchain-ollama

四.安装deepseek api接口
pip install langchain-deepseek
（pip freeze > pypackage-langchain-community-deepseek.txt 可以看安装的包）

五.安装向量数据库
pip install chromadb
pip install langchain-chroma
(记录：pip freeze > pypackage-langchain-chromadb.txt)

六.git上传与下载
1.上传
1）pip freeze > requirements.txt

2）git init（初始化仓库）

3）git remote add origin https://gitee.com/GUjw0929/mylangchain1.0.git （建立与远程仓库的连接，并给远程仓库起别名为origin）

4）git pull https://gitee.com/GUjw0929/mylangchain1.0.git "master"
(
    1.git pull 等价于 git fetch(从远程仓库下载最新的代码和分支信息，只下载，不合并) + git merge(将下
    载的远程代码合并到你本地当前分支)
    2.命令后的URL指向目标远程仓库，master指定要拉取的分支
    3.执行前需要确保在git仓库目录下，且有该远程仓库的访问权限
)


5）git status(查看修改状态)

6）git add . （放到暂存状态）
   git commit -m "init ~06"（提交到本地，并非远端）

7）git push -u origin "master"

2.下载
git clone https://gitee.com/GUjw0929/mylangchain1.0.git


3.使用
pip install -r requirements.txt
 



