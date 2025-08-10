<script setup>
import {ref} from 'vue'
import { onMounted } from 'vue';
import Cookies from 'js-cookie';
import router from '@/router';
import { getallpost } from '@/services/userService';

const postEntries = ref([]);
const tagMaps={
  'everyday':'日常',
  'tour':'旅游',
  'food':'美食',
  'Null':'无',
}

onMounted(async () => {
  try {
    const token = Cookies.get('auth_token');
    if (!token) {
      router.push('/');
      return;
    }


    // 1. 获取帖子数据
    const postResponse = await getallpost();
    console.log('获取的日记数据:', postResponse);
    postEntries.value = postResponse.data.posts.reverse();
    console.log('日记数据:', postEntries.value);

  } catch (error) {
    console.error('操作失败:', error);
    if (error.response?.status === 401) {
      // 清理token并跳转登录页
      localStorage.removeItem('auth_token');
      Cookies.remove('auth_token');
      router.push('/');
      alert('认证已失效，请重新登录');
    }
  }
});


</script>

<template>
  <div class="post-list">
    <ul>
      <li v-for="item in postEntries" :key="item.id">
          <h3 style="font-family: kaiti;">标题：{{ item.title }}</h3>
          <p style="font-family: kaiti;">作者: {{ item.username }}</p>
          <p style="font-family: kaiti;">日期: {{ item.created_at }}</p>
          <p style="font-family: kaiti; font-size:larger;">正文：{{ item.content }}</p>
          <p style="font-family: kaiti;">标签: {{ tagMaps[item.tag] }}</p>
          <br>
        <el-divider />
      </li>
    </ul>
  </div>

</template>

<style scoped>
.post-list {
  height: 850px;
  overflow-y: auto;
  background-color: white;
}
</style>
