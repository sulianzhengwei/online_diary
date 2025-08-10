<script setup>
import { ref, onMounted} from 'vue';
import { getUserInfo } from '@/services/userService';
import Cookies from 'js-cookie';
import router from '@/router';
import { getDiary,editDiary,deleteDiary } from '@/services/userService';
import { Edit, Delete } from '@element-plus/icons-vue';

const username = ref('');
const diaryEntries = ref([]);
const dialogEditDiaryVisible=ref(false)
const dialogDeleteDiaryVisible=ref(false)
const editId=ref('')
const editTitle=ref('')
const editDate=ref('')
const editContent=ref('')
const deleteId=ref('')
const deleteTitle=ref('')

onMounted(async () => {
  try {
    const token = Cookies.get('auth_token');
    if (!token) {
      router.push('/');
      return;
    }

    // 1. 获取用户信息
    const userResponse = await getUserInfo(token);
    username.value = userResponse.data.username;

    // 2. 获取日记数据
    const diaryResponse = await getDiary(username.value);
    diaryEntries.value = diaryResponse.data?.diaries.reverse() || [];
    console.log('日记数据:', diaryEntries.value);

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

const handleEdit=(item)=>{
    editId.value=item.id;
    editTitle.value=item.title;
    editDate.value=item.created_at;
    editContent.value=item.content;
    dialogEditDiaryVisible.value=true
}

const handleConfirm=async()=>{
   if(!editDate.value||!editTitle.value||!editContent.value){
    alert("请填写必填字段！");
   }
   else{
     try{
       editDate.value=new Date(new Date(editDate.value).getTime() + 8 * 60 * 60 * 1000).toISOString().split('T')[0];
       const result=await editDiary(editId.value,editTitle.value,editContent.value,editDate.value);
       alert("修改日记成功！")
       dialogEditDiaryVisible.value=false
     }catch(error){
       alert(error.status)
      }
    }
  }

  const handleDelete=async(item)=>{
    deleteId.value=item.id;
    deleteTitle.value=item.title;
    dialogDeleteDiaryVisible.value=true;
  }

  const confirmDelete=async()=>{
    console.log(deleteId.value)
    try{
      const result=await deleteDiary(deleteId.value);
      alert("删除日记成功！")
      dialogDeleteDiaryVisible.value=false;
      diaryEntries.value=diaryEntries.value.filter(item=>item.id!==deleteId.value);
    }catch(error){
      alert("删除日记失败！",error.status);
      console.log(error.status);
      dialogDeleteDiaryVisible.value=false;
    }
 }
</script>

<template>
  <p>这里是曾经写过的日记</p>
  <el-divider/>
  <h1 v-if="diaryEntries.length===0">这里空空如也</h1>
  <div class="diary-list">
    <ul>
      <li v-for="item in diaryEntries" :key="item.id">
          <h3 style="font-family: kaiti;;">标题：{{ item.title }}</h3>
          <p style="font-family: kaiti;">日期: {{ item.created_at }}</p>
          <p style="font-family: kaiti; font-size:larger;">正文：{{ item.content }}</p>
          <br>
          <el-button type="primary" @click="handleEdit(item)"><el-icon><Edit /></el-icon>修改</el-button>
          <el-button type="primary" @click="handleDelete(item)"><el-icon><Delete /></el-icon>删除</el-button>
        <el-divider />
      </li>
    </ul>
  </div>
   <el-dialog v-model="dialogEditDiaryVisible" title="修改日记" width="500" class="editdialog">
    <el-form>
      <el-form-item label="标题：" :label-width="formLabelWidth">
        <el-input v-model="editTitle" autocomplete="off" />
      </el-form-item>
      <el-form-item label="日期：">
      <el-col :span="11">
        <el-date-picker
          v-model="editDate"
          type="date"
          placeholder="请选择日期..."
          style="width: 100%"
        />
      </el-col>
    </el-form-item>
      <el-form-item label="正文：" :label-width="formLabelWidth">
        <el-input v-model="editContent" type="textarea" :rows="10" placeholder="请输入内容..." resize="vertical"/>
      </el-form-item>
    </el-form>
    <template #footer>
      <div class="dialog-footer">
        <el-button @click="dialogEditDiaryVisible = false">取消</el-button>
        <el-button type="primary" @click="handleConfirm">
          提交
        </el-button>
      </div>
    </template>
  </el-dialog>
  <el-dialog v-model="dialogDeleteDiaryVisible" width="30%" class="editdialog">
    <span>删除日记:{{ deleteTitle.value }}</span>
    <p>确定要删除这篇日记吗？</p>
      <el-button @click="dialogDeleteDiaryVisible = false">取消</el-button>
      <el-button type="primary" @click="confirmDelete(item)">确定</el-button>
  </el-dialog>
</template>

<style scoped>
.diary-list {
  height: 830px;
  overflow-y: auto;
}

.editdialog{
  z-index: 10;
}
</style>
