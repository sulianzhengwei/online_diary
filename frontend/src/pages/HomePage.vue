<script setup>
import {onMounted, ref} from 'vue'
import { HomeFilled,Compass,Upload,Back } from '@element-plus/icons-vue'
import Home from '@/components/HomeView.vue';
import Discover from '@/components/DiscoverPage.vue';
import Cookies from 'js-cookie';
import { getUserInfo } from '@/services/userService';
import router from '@/router';
import { ElMessage } from 'element-plus';

const currentComponent = ref(Home) // 默认显示 Home 组件
const activeIndex=ref('1')
const username = ref('')
const fileInput = ref(null);
// const avatarUrl = ref(''); // 存储头像URL
const componentsMap = {
  'Home': Home,
  'Discover':Discover,
}

const switchComponent=(name)=>{  //切换组件
  currentComponent.value=componentsMap[name];
}

const logout=() => {
  localStorage.removeItem('auth_token');
  Cookies.remove('auth_token');
  router.push('/');
  console.log('用户已登出');
}

onMounted(() => {
  const token = Cookies.get('auth_token');
  if (token) {
    getUserInfo(token).then(response => {
      username.value = response.data.username; // 假设返回的数据结构中有 role 字段
      console.log('用户角色:', username.value);
      // 可以在这里处理用户信息，比如存储到状态管理或显示在界面上
    }).catch(error => {
      if (error.response && error.response.status === 401) {
        router.push('/');
        localStorage.removeItem('auth_token');
        Cookies.remove('auth_token');
        alert('认证已失效，请重新登录');
      } else {
        console.error('获取用户信息失败:', error);
      }
    });
  } else {
    router.push('/');
    console.warn('未找到认证令牌');
  }
  console.log('HomePage mounted');
});

// 触发文件选择
const triggerUpload = () => {
  fileInput.value.click();
};

// 处理文件选择
const handleFileChange = (e) => {
  const file = e.target.files[0];
  if (!file) return;

  // 验证文件类型和大小
  if (!file.type.startsWith('image/')) {
    ElMessage.error('请选择图片文件');
    return;
  }

  if (file.size > 2 * 1024 * 1024) { // 2MB限制
    ElMessage.error('图片大小不能超过2MB');
    return;
  }

  // 预览图片
  // const reader = new FileReader();
  // reader.onload = (event) => {
  //   avatarUrl.value = event.target.result;
  //   uploadToServer(file); // 实际提交到服务器
  // };
  // reader.readAsDataURL(file);
};

</script>
<template>
  <div class="page">
    <el-container class="page-container">
      <el-header class="header">
        <el-menu
         mode="horizontal"
         class="el-menu-demo"
         :default-active="activeIndex"
         >
          <el-menu-item index="1" @click="switchComponent('Home')"><el-icon><HomeFilled /></el-icon>主页</el-menu-item>
          <el-menu-item index="2" @click="switchComponent('Discover')"><el-icon><Compass /></el-icon>发现</el-menu-item>
          <div class="avator">
            <el-dropdown placement="bottom-start">
               <el-avatar :size="50" :src="circleUrl" />
                <template #dropdown>
                   <el-dropdown-menu>
                     <el-dropdown-item @click="triggerUpload"><el-icon ><Upload /></el-icon>切换头像</el-dropdown-item>
                     <input
                       ref="fileInput"
                       type="file"
                       accept="image/*"
                       style="display: none"
                       @change="handleFileChange"
                     />
                     <el-dropdown-item @click="logout"><el-icon><Back /></el-icon>退出登录</el-dropdown-item>
                   </el-dropdown-menu>
                </template>
            </el-dropdown>
          </div>
        </el-menu>
      </el-header>
      <!-- 可切换组件 -->
      <component :is="currentComponent" :username="username"/>
    </el-container>
  </div>
</template>
<style scoped>
.page {
  width: 100vw; /* 视窗宽度 */
  height: 100vh; /* 视窗高度 */
  margin: 0;
  padding: 0;
  overflow: hidden;
}

.page-container {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column; /* 垂直排列子元素（header 在上，content 在下） */
}

.header {
  width: 100%;
  height: 60px; /* 固定头部高度 */
  padding: 0 0px; /* 内边距 */
  background-color: #f5f7fa; /* 背景色 */
  border-bottom: 3px solid #e5e7eb; /* 底部边框分隔 */
}

.footer{
  text-align: center;
}

.avator{
  position: absolute;
  right: 5px;
}
</style>

