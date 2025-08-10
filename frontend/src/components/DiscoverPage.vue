<script setup>
import {  ref } from 'vue';
import {  Plus } from '@element-plus/icons-vue';
//导入组件
import allPost from '@/components/discoverComponet/allPost.vue';
import myPost from '@/components/discoverComponet/myPost.vue';
import everydayPost from '@/components/discoverComponet/everydayPost.vue';
import tourPost from '@/components/discoverComponet/tourPost.vue';
import foodPost from '@/components/discoverComponet/foodPost.vue';

import { UploadPost } from '@/services/userService';
import Cookies from 'js-cookie';


const dialogAddPostVisible = ref(false);
const currentComponent=ref(allPost)
const addTitle = ref('');
const addDate = ref('');
const addContent = ref('');
const selectTag = ref('');
const componetMaps={
   'allPost':allPost,
   'myPost':myPost,
   'everydayPost':everydayPost,
   'tourPost':tourPost,
   'foodPost':foodPost,
}
const props = defineProps({
  username: {
    type: String,
    default: ''
  }
});

const switchComponent=(name)=>{
  currentComponent.value=componetMaps[name]
}

const handleAdd = () => {
  dialogAddPostVisible.value = true;
};

const handleConfirm = async () => {  // 改为async/await
  if (!addTitle.value || !addDate.value || !addContent.value||!selectTag.value) {
    alert("请填写必填字段！");
    return;
  }

  try {
    // 格式化日期
    const formattedDate = new Date(new Date(addDate.value).getTime() + 8 * 60 * 60 * 1000)
      .toISOString().split('T')[0];

    // 组装符合后端期望的数据结构
    const postData = {
      token: Cookies.get('auth_token'),
      title: addTitle.value,
      date: formattedDate,
      content: addContent.value,
      tag: selectTag.value
    };

    const response = await UploadPost(postData);
    console.log('帖子发布成功:', response.data.message);
    alert("帖子发布成功");

    // 清空表单
    addTitle.value = '';
    addDate.value = '';
    addContent.value = '';
    selectTag.value = '';

  } catch (error) {
    console.error('提交失败:', error);
    alert(`提交失败: ${error.response?.data?.detail || error.message}`);
  } finally {
    dialogAddPostVisible.value = false;
  }
};
</script>

<template>
    <el-container>
        <div class="fixed-add-button">
          <el-button
            type="primary"
            circle
            class="add-button"
            @click="handleAdd"
          >
            <el-icon :size="24"><Plus /></el-icon>
          </el-button>
        </div>
        <el-dialog v-model="dialogAddPostVisible" title="发帖" width="500" class="editdialog">
          <el-form>
            <el-form-item label="标题：" :label-width="formLabelWidth">
              <el-input v-model="addTitle" autocomplete="off" placeholder="请输入标题..."/>
            </el-form-item>
            <el-form-item label="日期：">
              <el-col :span="11">
               <el-date-picker
                 v-model="addDate"
                 type="date"
                 placeholder="请选择日期..."
                 style="width: 100%"
               />
              </el-col>
           </el-form-item>
           <el-form-item label="正文：" :label-width="formLabelWidth">
             <el-input v-model="addContent" type="textarea" :rows="10" placeholder="请输入内容..." resize="vertical"/>
           </el-form-item>
           <el-form-item label="标签：" :label-width="formLabelWidth">
             <el-select v-model="selectTag" placeholder="请选择标签..." style="width: 150px">
                 <el-option label="日常" value="everyday" />
                 <el-option label="旅游" value="tour" />
                 <el-option label="美食" value="food" />
                 <el-option label="无"   value="Null" />
             </el-select>
           </el-form-item>
          </el-form>
           <template #footer>
             <div class="dialog-footer">
              <el-button @click="dialogAddPostVisible = false">取消</el-button>
              <el-button type="primary" @click="handleConfirm">提交</el-button>
             </div>
           </template>
        </el-dialog>
        <el-aside width="200px" class="aside">
          <el-row>
            <el-col>
              <p class="mb-2">{{ username }}</p>
              <el-menu default-active="2" class="el-menu-vertical-demo">
                 <el-menu-item index="1" @click="switchComponent('myPost')"><el-icon><Notebook /></el-icon><span>我的帖子</span></el-menu-item>
                 <el-menu-item index="2" @click="switchComponent('allPost')"><el-icon><Notebook /></el-icon><span>全部</span></el-menu-item>
                 <el-menu-item index="3" @click="switchComponent('everydayPost')"><el-icon><Clock /></el-icon><span>日常</span></el-menu-item>
                 <el-menu-item index="4" @click="switchComponent('tourPost')"><el-icon><Clock /></el-icon><span>旅游</span></el-menu-item>
                 <el-menu-item index="5" @click="switchComponent('foodPost')"><el-icon><Clock /></el-icon><span>美食</span></el-menu-item>
              </el-menu>
            </el-col>
          </el-row>
        </el-aside>
        <el-container>
          <el-main>
            <component :is="currentComponent" />
          </el-main>
          <el-footer class="footer">2025 版权所有|杨旭豪</el-footer>
        </el-container>
    </el-container>
</template>

<style scoped>
.footer{
  text-align: center;
}

.fixed-add-button {
  position: fixed;
  right: 40px;
  bottom: 40px;
  z-index: 1000;
}

.add-button {
  width: 56px;
  height: 56px;
  background-color: #409eff; /* Element Plus 主蓝色 */
  color: white;
  font-size: 24px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  transition: all 0.3s;
}

.add-button:hover {
  background-color: #66b1ff; /* 浅一点的蓝色 */
  transform: scale(1.05);
}

.add-button:active {
  background-color: #3a8ee6; /* 深一点的蓝色 */
  transform: scale(0.95);
}

/* 确保图标垂直居中 */
.el-icon {
  display: flex;
  align-items: center;
  justify-content: center;
}

.mb-2{
  font-size: 30px;
}
</style>
