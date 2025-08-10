<script setup>
import {ref} from 'vue'
import { Notebook,Clock } from '@element-plus/icons-vue';
import keepDiary from './keepDiary.vue';
import pastDiary from './pastDiary.vue';

const currentComponent=ref(keepDiary)
const componetMaps={
   'keepDiary':keepDiary,
   'pastDiary':pastDiary
}

const switchComponent=(name)=>{
  currentComponent.value=componetMaps[name]
}

const props = defineProps({
  username: {
    type: String,
    default: ''
  }
});

</script>
<template>
      <el-container>
        <el-aside width="200px" class="aside">
          <el-row>
            <el-col>
              <p class="mb-2">{{ username }}</p>
              <el-menu>
                 <el-menu-item index="1" @click="switchComponent('keepDiary')"><el-icon><Notebook /></el-icon><span>写日记</span></el-menu-item>
                 <el-menu-item index="2" @click="switchComponent('pastDiary')"><el-icon><Clock /></el-icon><span>历史日记</span></el-menu-item>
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

.aside{
  border-right: 3px solid #e5e7eb;;
}

.mb-2{
  font-size: 30px;
}
</style>

