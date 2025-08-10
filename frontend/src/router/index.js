// src/router/index.js
import { createRouter, createWebHistory } from 'vue-router';
import Login from '../pages/LoginPage.vue';
import Home from '@/pages/HomePage.vue';
import Register from '@/pages/RegistPage.vue';
// 定义路由规则
const routes = [
  { path: '/', name: 'Login', component: Login },//登录页面
  { path:'/Home', name:'Home', component: Home }, //主页面
  { path:'/Register',name:'Register',component:Register}
  // 可以添加更多路由...
];

// 创建路由实例
const router = createRouter({
  history: createWebHistory(), // 使用HTML5 history模式（无#号）
  routes // 传入路由规则
});

export default router;
