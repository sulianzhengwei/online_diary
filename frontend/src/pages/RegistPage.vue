<script setup>
import {ref} from 'vue'
import {Regist} from '@/services/userService'
import router from '@/router'

const username=ref('')
const password=ref('')
const repeatPassword=ref('')

const handleRegister =async()=>{
  if(!username.value||!password.value||!repeatPassword.value){
    alert("请将字段填写完！")
  }
  else if(!(password.value===repeatPassword.value)){
    alert("两次密码输入不相同！")
    repeatPassword.value=''
  }
  else{
    try{
    const result=await Regist(username.value,password.value);
    console.log('注册成功:',result.message);
    alert("注册成功，点击跳转到登录页面");
    router.push('/');
   }catch(error){
    if(error.status===401){
      alert("用户已存在！");
      username.value='';
      password.value='';
      repeatPassword.value='';
    }
    else{
      alert("注册失败！")
    }
    };
  }
}

</script>

<template>
  <el-card class="register-card">
    <div class="register-header">
      <h2>注册新用户</h2>
    </div>
    <div class="register-body">
      <el-form label-position="top">
        <el-form-item label="用户名：" class="form-item">
          <el-input
            v-model="username"
            placeholder="请输入用户名..."
            :prefix-icon="User"
            clearable
          />
        </el-form-item>

        <el-form-item label="密码：" class="form-item">
          <el-input
            v-model="password"
            type="password"
            placeholder="请输入密码..."
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>

         <el-form-item label="请再次输入密码：" class="form-item">
          <el-input
            v-model="repeatPassword"
            type="password"
            placeholder="请再次输入密码..."
            :prefix-icon="Lock"
            show-password
          />
        </el-form-item>

        <el-button
          type="primary"
          class="register-btn"
          @click="handleRegister()"
        >
          注册
        </el-button>
        <br>
        <el-link
        type="info"
        class="return"
          href="/"
        >
          返回
        </el-link>

      </el-form>
    </div>
  </el-card>
</template>

<style scoped>
.register-card {
  width: 380px;
  border-radius: 12px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.1);
  border: none;
}

.register-header {
  text-align: center;
  margin-bottom: 24px;
}

.register-header h2 {
  color: #303133;
  font-size: 20px;
  font-weight: 500;
}

.form-item {
  margin-bottom: 22px;
}

.form-item :deep(.el-form-item__label) {
  font-size: 14px;
  color: #606266;
  padding-bottom: 8px;
}

.register-btn {
  width: 100%;
  height: 42px;
  font-size: 16px;
  letter-spacing: 2px;
  margin-top: 10px;
}

.register-btn {
  width: 100%;
  height: 42px;
  font-size: 16px;
  letter-spacing: 2px;
  margin-top: 10px;
}

.return{
  width: 100%;
  text-align: center;
  font-size: 16px;
}
</style>
