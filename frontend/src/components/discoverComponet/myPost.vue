<script setup>
import { ref, onMounted} from 'vue';
import { getpostbyusername, getUserInfo } from '@/services/userService';
import Cookies from 'js-cookie';
import router from '@/router';
import { Edit, Delete } from '@element-plus/icons-vue';
import { editpost, deletepost } from '@/services/userService';

const username = ref('');
const postEntries = ref([]);
const postEditPostVisible = ref(false);
const postDeletePostVisible = ref(false);
const editId = ref('');
const editTitle = ref('');
const editContent = ref('');
const editDate = ref('');
const editTag = ref('');
const deleteId = ref('');
const deleteTitle = ref('');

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

    // 1. 获取用户信息
    const userResponse = await getUserInfo(token);
    username.value = userResponse.data.username;

    // 2. 获取帖子数据
    const postResponse = await getpostbyusername(username.value);
    postEntries.value = postResponse.data?.posts.reverse() || [];
    console.log('帖子数据:', postEntries.value);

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
    postEditPostVisible.value=true
}

const handleConfirm=()=>{
   if(!editDate.value||!editTitle.value||!editContent.value){
    alert("请填写必填字段！");
   }
   else{
     try{
       editDate.value=new Date(new Date(editDate.value).getTime() + 8 * 60 * 60 * 1000).toISOString().split('T')[0];
       const result= editpost(editId.value,editTitle.value,editContent.value,editDate.value,editTag.value);
       alert("修改日记成功！")
       postEditPostVisible.value=false
     }catch(error){
       alert(error.status)
      }
    }
  }

  const handleDelete=(item)=>{
    deleteId.value=item.id;
    deleteTitle.value=item.title;
    postDeletePostVisible.value=true;
    console.log(postDeletePostVisible.value)
  }

  const confirmDelete=()=>{
    console.log(deleteId.value)
    try{
      const result=deletepost(deleteId.value);
      alert("删除帖子成功！")
      postDeletePostVisible.value=false;
      postEntries.value=postEntries.value.filter(item=>item.id!==deleteId.value);
    }catch(error){
      alert("删除帖子失败！",error.status);
      console.log(error.status);
      postDeletePostVisible.value=false;
    }
 }
</script>


<template>
 <p>这里是你发布的帖子</p>
  <el-divider/>
  <h1 v-if="postEntries.length===0">这里空空如也</h1>
  <div class="post-list">
    <ul>
      <li v-for="item in postEntries" :key="item.id">
          <h3 style="font-family: kaiti;;">标题：{{ item.title }}</h3>
          <p style="font-family: kaiti;">日期: {{ item.created_at }}</p>
          <p style="font-family: kaiti; font-size:larger;">正文：{{ item.content }}</p>
          <p style="font-family: kaiti; font-size:larger;">标签：{{ tagMaps[item.tag] }}</p>
          <br>
          <el-button type="primary" @click="handleEdit(item)"><el-icon><Edit /></el-icon>修改</el-button>
          <el-button type="primary" @click="handleDelete(item)"><el-icon><Delete /></el-icon>删除</el-button>
        <el-divider />
      </li>
    </ul>
  </div>
   <el-dialog v-model="postEditPostVisible" title="修改帖子" width="500" class="editdialog">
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
      <el-form-item label="标签：" :label-width="formLabelWidth">
             <el-select v-model="editTag" placeholder="请选择标签..." style="width: 150px">
                 <el-option label="日常" value="everyday" />
                 <el-option label="旅游" value="tour" />
                 <el-option label="美食" value="food" />
                 <el-option label="无"   value="Null" />
             </el-select>
           </el-form-item>
    </el-form>
    <template #footer>
      <div class="dialog-footer">
        <el-button @click="postEditDiaryVisible = false">取消</el-button>
        <el-button type="primary" @click="handleConfirm">
          提交
        </el-button>
      </div>
    </template>
  </el-dialog>
  <el-dialog v-model="postDeletePostVisible" width="30%" class="editdialog">
    <span>删除帖子:{{ deleteTitle.value }}</span>
    <p>确定要删除这篇帖子吗？</p>
      <el-button @click="postDeletePostVisible = false">取消</el-button>
      <el-button type="primary" @click="confirmDelete(item)">确定</el-button>
  </el-dialog>
</template>

<style scoped>
.post-list {
  height: 850px;
  overflow-y: auto;
  background-color: white;
}

.editdialog{
  z-index: 10;
}
</style>
