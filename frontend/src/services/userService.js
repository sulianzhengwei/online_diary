import api from './api'

export const getTodo = (title) => api.get(`/todo/${title}`);

export const getUser=()=>api.get('/user/');

export const Login = (username, password) => {
  console.log("发送给后端的数据:", { username, password });
  try{
    return api.post('Login',{
      username,
      password
    })
  } catch (error) {
    if(error.response && error.response.status === 401) {
      console.error("用户名或密码错误");
      return{
        error: "用户名或密码错误",
        status: 401
      }; // 或者抛出错误
    }
 }
};

export const getUserInfo = (token) => {
  try{
    const respones =  api.get(`/userInfo/${token}`);
    return respones;
  } catch (error) {
    if(error.response && error.response.status === 401) {
      console.error("Token无效或已过期");
      return{
        error: "Token无效或已过期",
        status: 401
      }; // 或者抛出错误
    }
   }
}

export const UploadDiary = (token, title, date, content) => {
  console.log("发送给后端的数据:", { token, title, date, content });
  return api.post('/uploaddiary/', {
    token,       // 普通字符串
    title,       // 普通字符串
    date, // 普通字符串
    content      // 普通字符串
  });
}

export const getDiary = (username) => {
  console.log("发送给后端的数据:", { username });
  return api.get(`/getdiary/${username}`);
}

export const Regist=async(username,password)=>{
  console.log("发送给后端的数据:",{username,password});
  try {
    const response = await api.post('/Regist', {
      username,
      password
    });
    return response.data; // 成功时返回数据
  } catch (error) {
    // 统一转换错误格式
    if (error.response) {
      // 后端返回的结构化错误
      throw {
        status: error.response.status,
        message: error.response.data?.detail || '注册失败'
      };
    } else {
      // 网络或其他错误
      throw {
        status: 500,
        message: '网络错误，请稍后重试'
      };
    }
  }
}

export const editDiary=async(id,title,content,created_at)=>{
  console.log("发送给后端的数据:",{id,title,content,created_at})
  try{
    const respones = await api.post('/editDiary',{
      id,
      title,
      content,
      created_at
    })
    return respones.data;
  }catch(error){
    if(error.respones){
      throw {
        status: 404,
        message: error.response.data?.detail || '修改失败'
      };
    }
    else {
      // 网络或其他错误
      throw {
        status: 500,
        message: '网络错误，请稍后重试'
      };
    }
  }
}

export const deleteDiary = (id) => {
  console.log("发送给后端的数据:", { id });
  try {
    const response = api.delete(`/deleteDiary/${id}`);
    return response.data; // 成功时返回数据
  } catch (error) {
    // 统一转换错误格式
    if (error.response) {
      // 后端返回的结构化错误
      throw {
        status: error.response.status,
        message: error.response.data?.detail || '删除失败'
      };
    } else {
      // 网络或其他错误
      throw {
        status: error.status ,
        message: '网络错误，请稍后重试'
      };
    }
  }
}


export const UploadPost = (Postdata) => {
  console.log("发送给后端的数据:",Postdata );
  return api.post('/uploadpost/', Postdata);
}

export const getallpost = () => {
  return api.get('/getallpost/');
}

export const getpostbytag = (tag) => {
  console.log("发送给后端的数据:", { tag });
  return api.get(`/getpostbytag/${tag}`);
}

export const getpostbyusername=(username)=>{
  console.log("发送给后端的数据",{username})
  return api.get(`/getpostbyusername/${username}`)
}

export const editpost=async(id,title,content,created_at,tag)=>{
  console.log("发送给后端的数据:",{id,title,content,created_at,tag})
  try{
    const respones = await api.post('/editpost',{
      id,
      title,
      content,
      created_at,
      tag
    })
    return respones.data;
  }catch(error){
    if(error.respones){
      throw {
        status: 404,
        message: error.response.data?.detail || '修改失败'
      };
    }
    else {
      // 网络或其他错误
      throw {
        status: 500,
        message: '网络错误，请稍后重试'
      };
    }
  }
}

export const deletepost = (id) => {
  console.log("发送给后端的数据:", { id });
  try {
    const response = api.delete(`/deletepost/${id}`);
    return response.data; // 成功时返回数据
  } catch (error) {
    // 统一转换错误格式
    if (error.response) {
      // 后端返回的结构化错误
      throw {
        status: error.response.status,
        message: error.response.data?.detail || '删除失败'
      };
    } else {
      // 网络或其他错误
      throw {
        status: error.status ,
        message: '网络错误，请稍后重试'
      };
    }
  }
}
