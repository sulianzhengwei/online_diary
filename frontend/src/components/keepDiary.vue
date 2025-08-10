<script setup>
import { ref } from 'vue';
import { UploadFilled } from '@element-plus/icons-vue';
import { UploadDiary } from '@/services/userService';
import Cookies from 'js-cookie';
const form = ref({
  title: '',
  date: '',
  content: ''
});

const handleSubmit = () => {
  if(!form.value.title || !form.value.date || !form.value.content) {
    alert('请填写所有字段');
    return;
  }
  else{
    const token = Cookies.get('auth_token');
    const formattedDate = new Date(new Date(form.value.date).getTime() + 8 * 60 * 60 * 1000).toISOString().split('T')[0]; // 格式化日期
    form.value.date = formattedDate; // 更新表单中的日期格式
    console.log('提交的日记内容:', form.value);
    UploadDiary(token, form.value.title,form.value.date,form.value.content).then(response => {
      console.log('日记上传成功:', response);
      alert('日记上传成功');
      form.value = { title: '', date: '', content: '' }; // 清空表单
    }).catch(error => {
      console.error('日记上传失败:', error);
      alert('日记上传失败，请稍后再试');
    });
  }
}
</script>
<template>
  <div class="form-container">
   <el-form class="form" :model="form" label-width="auto">
     <el-form-item label="标题：">
       <el-input v-model="form.title" placeholder="请输入标题..."/>
     </el-form-item>
     <el-form-item label="日期：">
      <el-col :span="11">
        <el-date-picker
          v-model="form.date"
          type="date"
          placeholder="请选择日期..."
          style="width: 100%"
        />
      </el-col>
    </el-form-item>
    <el-form-item label="内容：">
      <el-input v-model="form.content" type="textarea" :rows="10" placeholder="请输入内容..." resize="vertical"/>
    </el-form-item>
    <el-button type="primary" @click="handleSubmit">提交<el-icon><UploadFilled /></el-icon></el-button>
   </el-form>
  </div>
</template>

<style scoped>

</style>
