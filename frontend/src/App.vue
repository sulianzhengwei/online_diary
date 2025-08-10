<script setup>

</script>

<template>
    <div id="app">
       <router-view />
    </div>
</template>

<style>
 /* 注意：这里去掉了 scoped，因为需要作用于全局布局 */
 html, body {
  margin: 0;
  padding: 0;
  height: 100%; /* 让 html 和 body 占满整个屏幕高度 */
  width: 100%;
}

 #app {
  /* 核心：使用 flex 布局居中 */
  display: flex;
  justify-content: center; /* 水平居中 */
  align-items: center; /* 垂直居中 */
  min-height: 100vh; /* 确保容器高度至少等于屏幕高度 */
  width: 100%; /* 宽度占满屏幕 */
  /* 可选：添加背景色区分区域 */
  background-color: #f5f7fa;
}

</style>
