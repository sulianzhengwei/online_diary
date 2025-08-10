<template>
  <el-card class="login-card">
    <div class="login-header">
      <h2>用户登录</h2>
    </div>
    <div class="login-body">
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

        <el-button
          type="primary"
          class="login-btn"
          @click="handleLogin"
        >
          登 录
        </el-button>
      </el-form>
    </div>
    <div class="login-footer">
      <el-link type="info">忘记密码</el-link>
      <el-divider direction="vertical"></el-divider>
      <el-link type="info" href="/Register">注册账号</el-link>
    </div>
  </el-card>
</template>

<script setup>
import { ref, } from 'vue'
import { User,Lock } from '@element-plus/icons-vue'
import { Login } from '@/services/userService'
import Cookies from 'js-cookie'
import router from '@/router'
const username = ref('')
const password = ref('')

const handleLogin = async() => {
  // 登录逻辑
  try{
   const response = await Login(username.value,password.value);
   console.log(response);
   const token = response.data.token;
   Cookies.set('auth_token', token, {
      // expires: 7, // 过期时间（天）
      secure: true, // 只在HTTPS连接下传输
      sameSite: 'strict' // 防止CSRF攻击
    })
   console.log("登录成功,token:", token);
   router.push('/Home');
  }catch(error){
   alert("登录失败:",error.response?.data?.detail || error.message);
   console.error("登录失败",error)
  }
}
</script>

<style scoped>
.login-card {
  width: 380px;
  border-radius: 12px;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.1);
  border: none;
}

.login-header {
  text-align: center;
  margin-bottom: 24px;
}

.login-header h2 {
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

.login-btn {
  width: 100%;
  height: 42px;
  font-size: 16px;
  letter-spacing: 2px;
  margin-top: 10px;
}

.login-footer {
  display: flex;
  justify-content: center;
  align-items: center;
  margin-top: 20px;
}

.login-footer .el-divider {
  margin: 0 12px;
  background-color: #dcdfe6;
}
</style>
