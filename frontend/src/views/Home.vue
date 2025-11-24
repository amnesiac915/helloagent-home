<template>
  <div class="home-container">
    <!-- 背景装饰 -->
    <div class="bg-decoration">
      <div class="circle circle-1"></div>
      <div class="circle circle-2"></div>
      <div class="circle circle-3"></div>
    </div>

    <!-- 页面标题 -->
    <div class="page-header">
      <div class="icon-wrapper">
        <span class="icon">🏠</span>
      </div>
      <h1 class="page-title">智慧家政助手</h1>
      <p class="page-subtitle">专业的家政服务规划，让您的生活更轻松舒适</p>
    </div>

    <a-card class="form-card" :bordered="false">
      <a-form
        :model="formData"
        layout="vertical"
        @finish="handleSubmit"
      >
        <!-- 第一步:服务基本信息 -->
        <div class="form-section">
          <div class="section-header">
            <span class="section-icon">📝</span>
            <span class="section-title">服务基本信息</span>
          </div>

          <a-row :gutter="24">
            <a-col :span="8">
              <a-form-item name="service_type" :rules="[{ required: true, message: '请选择服务类型' }]">
                <template #label>
                  <span class="form-label">服务类型</span>
                </template>
                <a-select
                  v-model:value="formData.service_type"
                  size="large"
                  class="custom-select"
                  placeholder="选择服务类型"
                >
                  <a-select-option value="保洁服务">🧹 保洁服务</a-select-option>
                  <a-select-option value="美容服务">💇 美容服务</a-select-option>
                  <a-select-option value="维修服务">🔧 维修服务</a-select-option>
                  <a-select-option value="老人照护">👵 老人照护</a-select-option>
                  <a-select-option value="幼儿照看">👶 幼儿照看</a-select-option>
                  <a-select-option value="宠物照看">🐶 宠物照看</a-select-option>
                  <a-select-option value="烹饪服务">🍳 烹饪服务</a-select-option>
                  <a-select-option value="代购服务">🛒 代购服务</a-select-option>
                  <a-select-option value="其他服务">🔍 其他服务</a-select-option>
                </a-select>
              </a-form-item>
            </a-col>
            <a-col :span="8">
              <a-form-item name="address" :rules="[{ required: true, message: '请输入服务地址' }]">
                <template #label>
                  <span class="form-label">服务地址</span>
                </template>
                <a-input
                  v-model:value="formData.address"
                  placeholder="例如: 北京市朝阳区xxx小区1号楼101"
                  size="large"
                  class="custom-input"
                >
                  <template #prefix>
                    <span style="color: #1890ff;">📍</span>
                  </template>
                </a-input>
              </a-form-item>
            </a-col>
            <a-col :span="4">
              <a-form-item name="duration" :rules="[{ required: true, message: '请选择服务时长' }]">
                <template #label>
                  <span class="form-label">服务时长</span>
                </template>
                <a-select
                  v-model:value="formData.duration"
                  size="large"
                  class="custom-select"
                  placeholder="选择时长"
                >
                  <a-select-option v-for="hours in [1,2,3,4,5,6,7,8]" :key="hours" :value="hours">
                    {{ hours }} 小时
                  </a-select-option>
                </a-select>
              </a-form-item>
            </a-col>
            <a-col :span="4">
              <a-form-item name="emergency">
                <template #label>
                  <span class="form-label">加急服务</span>
                </template>
                <a-switch
                  v-model:checked="formData.emergency"
                  size="large"
                  checked-children="是"
                  un-checked-children="否"
                />
              </a-form-item>
            </a-col>
          </a-row>
        </div>

        <!-- 第二步:服务时间 -->
        <div class="form-section">
          <div class="section-header">
            <span class="section-icon">⏰</span>
            <span class="section-title">服务时间</span>
          </div>

          <a-row :gutter="24">
            <a-col :span="8">
              <a-form-item name="service_date" :rules="[{ required: true, message: '请选择服务日期' }]">
                <template #label>
                  <span class="form-label">服务日期</span>
                </template>
                <a-date-picker
                  v-model:value="formData.service_date"
                  style="width: 100%"
                  size="large"
                  class="custom-input"
                  placeholder="选择日期"
                  :disabled-date="disabledDate"
                />
              </a-form-item>
            </a-col>
            <a-col :span="8">
              <a-form-item name="service_time" :rules="[{ required: true, message: '请选择服务时间' }]">
                <template #label>
                  <span class="form-label">服务时间</span>
                </template>
                <a-time-picker
                  v-model:value="formData.service_time"
                  style="width: 100%"
                  size="large"
                  class="custom-input"
                  placeholder="选择时间"
                  format="HH:mm"
                  :minute-step="30"
                />
              </a-form-item>
            </a-col>
            <a-col :span="8">
              <a-form-item name="budget">
                <template #label>
                  <span class="form-label">预算(元)</span>
                </template>
                <a-input-number
                  v-model:value="formData.budget"
                  :min="50"
                  :max="2000"
                  :step="50"
                  style="width: 100%"
                  size="large"
                  placeholder="可选，例如: 200"
                >
                  <template #prefix>
                    <span style="color: #1890ff;">💰</span>
                  </template>
                </a-input-number>
              </a-form-item>
            </a-col>
          </a-row>
        </div>

        <!-- 第三步:工作人员要求 -->
        <div class="form-section">
          <div class="section-header">
            <span class="section-icon">👷</span>
            <span class="section-title">工作人员要求</span>
          </div>

          <a-row :gutter="24">
            <a-col :span="8">
              <a-form-item name="worker_gender">
                <template #label>
                  <span class="form-label">性别偏好</span>
                </template>
                <a-select v-model:value="formData.worker_gender" size="large" class="custom-select" placeholder="不限">
                  <a-select-option value="女性">👩 女性</a-select-option>
                  <a-select-option value="男性">👨 男性</a-select-option>
                  <a-select-option value="不限">👥 不限</a-select-option>
                </a-select>
              </a-form-item>
            </a-col>
            <a-col :span="16">
              <a-form-item name="worker_skills">
                <template #label>
                  <span class="form-label">所需技能</span>
                </template>
                <div class="skill-tags">
                  <a-checkbox-group v-model:value="formData.worker_skills" class="custom-checkbox-group">
                    <a-checkbox value="基础保洁" class="skill-tag">🧹 基础保洁</a-checkbox>
                    <a-checkbox value="深度保洁" class="skill-tag">✨ 深度保洁</a-checkbox>
                    <a-checkbox value="烹饪" class="skill-tag">🍳 烹饪</a-checkbox>
                    <a-checkbox value="老人护理" class="skill-tag">👵 老人护理</a-checkbox>
                    <a-checkbox value="幼儿护理" class="skill-tag">👶 幼儿护理</a-checkbox>
                    <a-checkbox value="宠物护理" class="skill-tag">🐶 宠物护理</a-checkbox>
                    <a-checkbox value="管道维修" class="skill-tag">🔧 管道维修</a-checkbox>
                    <a-checkbox value="电器维修" class="skill-tag">⚡ 电器维修</a-checkbox>
                    <a-checkbox value="美容美发" class="skill-tag">💇 美容美发</a-checkbox>
                  </a-checkbox-group>
                </div>
              </a-form-item>
            </a-col>
          </a-row>
        </div>

        <!-- 第四步:特殊要求 -->
        <div class="form-section">
          <div class="section-header">
            <span class="section-icon">💬</span>
            <span class="section-title">特殊要求</span>
          </div>

          <a-form-item name="special_requirements">
            <div class="requirement-tags">
              <a-checkbox-group v-model:value="formData.special_requirements" class="custom-checkbox-group">
                <a-checkbox value="需要自带清洁工具" class="requirement-tag">🧰 需要自带清洁工具</a-checkbox>
                <a-checkbox value="家有宠物需注意" class="requirement-tag">🐾 家有宠物需注意</a-checkbox>
                <a-checkbox value="有老人需要照顾" class="requirement-tag">👵 有老人需要照顾</a-checkbox>
                <a-checkbox value="有小孩需要看护" class="requirement-tag">👶 有小孩需要看护</a-checkbox>
                <a-checkbox value="需要专业设备" class="requirement-tag">🔧 需要专业设备</a-checkbox>
                <a-checkbox value="对清洁剂过敏" class="requirement-tag">⚠️ 对清洁剂过敏</a-checkbox>
              </a-checkbox-group>
            </div>
            <a-textarea
              v-model:value="customRequirement"
              placeholder="请输入其他特殊要求..."
              :rows="2"
              size="large"
              class="custom-textarea"
              style="margin-top: 12px"
            />
          </a-form-item>
        </div>

        <!-- 提交按钮 -->
        <a-form-item>
          <a-button
            type="primary"
            html-type="submit"
            :loading="loading"
            size="large"
            block
            class="submit-button"
          >
            <template v-if="!loading">
              <span class="button-icon">🚀</span>
              <span>开始规划我的家政服务</span>
            </template>
            <template v-else>
              <span>正在生成中...</span>
            </template>
          </a-button>
        </a-form-item>

        <!-- 加载进度条 -->
        <a-form-item v-if="loading">
          <div class="loading-container">
            <a-progress
              :percent="loadingProgress"
              status="active"
              :stroke-color="{
                '0%': '#667eea',
                '100%': '#764ba2',
              }"
              :stroke-width="10"
            />
            <p class="loading-status">
              {{ loadingStatus }}
            </p>
          </div>
        </a-form-item>
      </a-form>
    </a-card>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, watch } from 'vue'
import { useRouter } from 'vue-router'
import { message } from 'ant-design-vue'
import { generateServicePlan } from '@/services/api'
import type { ServiceFormData } from '@/types'
import type { Dayjs } from 'dayjs'
import dayjs from 'dayjs'

const router = useRouter()
const loading = ref(false)
const loadingProgress = ref(0)
const loadingStatus = ref('')
const customRequirement = ref('')

const formData = reactive<ServiceFormData & { service_date: Dayjs | null; service_time: Dayjs | null }>({
  service_type: '保洁服务',
  address: '',
  service_date: null,
  service_time: null,
  duration: 2,
  special_requirements: [],
  worker_gender: undefined,
  worker_skills: [],
  budget: undefined,
  emergency: false
})

// 禁用过去的日期
const disabledDate = (current: Dayjs) => {
  return current && current < dayjs().startOf('day')
}

// 监听自定义要求变化，自动添加到特殊要求
watch(customRequirement, (newValue) => {
  if (newValue.trim()) {
    const requirements = [...formData.special_requirements]
    const customReq = `其他要求: ${newValue.trim()}`

    // 移除之前的自定义要求
    const existingCustomIndex = requirements.findIndex(req => req.startsWith('其他要求:'))
    if (existingCustomIndex !== -1) {
      requirements.splice(existingCustomIndex, 1)
    }

    // 添加新的自定义要求
    requirements.push(customReq)
    formData.special_requirements = requirements
  }
})

const handleSubmit = async () => {
  // 验证必填字段
  if (!formData.service_date || !formData.service_time) {
    message.error('请选择服务日期和时间')
    return
  }

  if (formData.worker_skills.length === 0) {
    message.error('请选择至少一项所需技能')
    return
  }

  if (!formData.address.trim()) {
    message.error('请输入服务地址')
    return
  }

  loading.value = true
  loadingProgress.value = 0
  loadingStatus.value = '正在初始化...'

  // 模拟进度更新
  const progressInterval = setInterval(() => {
    if (loadingProgress.value < 90) {
      loadingProgress.value += 10

      // 更新状态文本
      if (loadingProgress.value <= 30) {
        loadingStatus.value = '🔍 正在匹配工作人员...'
      } else if (loadingProgress.value <= 50) {
        loadingStatus.value = '📋 正在规划服务项目...'
      } else if (loadingProgress.value <= 70) {
        loadingStatus.value = '💰 正在计算费用...'
      } else {
        loadingStatus.value = '🎯 正在生成服务计划...'
      }
    }
  }, 500)

  try {
    const requestData: ServiceFormData = {
      service_type: formData.service_type,
      address: formData.address,
      service_date: formData.service_date.format('YYYY-MM-DD'),
      service_time: formData.service_time.format('HH:mm'),
      duration: formData.duration,
      special_requirements: formData.special_requirements,
      worker_gender: formData.worker_gender,
      worker_skills: formData.worker_skills,
      budget: formData.budget,
      emergency: formData.emergency
    }

    console.log('发送服务计划请求:', requestData)
    const response = await generateServicePlan(requestData)
    console.log('收到服务计划响应:', response)

    clearInterval(progressInterval)
    loadingProgress.value = 100
    loadingStatus.value = '✅ 完成!'

    if (response.success && response.data) {
      // 保存到sessionStorage - 现在直接保存整个data
      sessionStorage.setItem('servicePlan', JSON.stringify(response.data))

      message.success('家政服务计划生成成功!')

      // 短暂延迟后跳转
      setTimeout(() => {
        console.log('准备跳转到结果页面...')
        router.push('/result')
      }, 500)
    } else {
      message.error(response.message || '生成失败')
      loading.value = false
      loadingProgress.value = 0
      loadingStatus.value = ''
    }
  } catch (error: any) {
    clearInterval(progressInterval)
    console.error('生成服务计划错误:', error)
    message.error(error.message || '生成服务计划失败,请稍后重试')
    loading.value = false
    loadingProgress.value = 0
    loadingStatus.value = ''
  }
}
</script>

<style scoped>
.home-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 60px 20px;
  position: relative;
  overflow: hidden;
}

/* 背景装饰 */
.bg-decoration {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  overflow: hidden;
}

.circle {
  position: absolute;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
  animation: float 20s infinite ease-in-out;
}

.circle-1 {
  width: 300px;
  height: 300px;
  top: -100px;
  left: -100px;
  animation-delay: 0s;
}

.circle-2 {
  width: 200px;
  height: 200px;
  top: 50%;
  right: -50px;
  animation-delay: 5s;
}

.circle-3 {
  width: 150px;
  height: 150px;
  bottom: -50px;
  left: 30%;
  animation-delay: 10s;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0) rotate(0deg);
  }
  50% {
    transform: translateY(-30px) rotate(180deg);
  }
}

/* 页面标题 */
.page-header {
  text-align: center;
  margin-bottom: 50px;
  animation: fadeInDown 0.8s ease-out;
  position: relative;
  z-index: 1;
}

.icon-wrapper {
  margin-bottom: 20px;
}

.icon {
  font-size: 80px;
  display: inline-block;
  animation: bounce 2s infinite;
}

@keyframes bounce {
  0%, 100% {
    transform: translateY(0);
  }
  50% {
    transform: translateY(-20px);
  }
}

.page-title {
  font-size: 56px;
  font-weight: 800;
  color: #ffffff;
  margin-bottom: 16px;
  text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.3);
  letter-spacing: 2px;
}

.page-subtitle {
  font-size: 20px;
  color: rgba(255, 255, 255, 0.95);
  margin: 0;
  font-weight: 300;
}

/* 表单卡片 */
.form-card {
  max-width: 1400px;
  margin: 0 auto;
  border-radius: 24px;
  box-shadow: 0 30px 80px rgba(0, 0, 0, 0.4);
  animation: fadeInUp 0.8s ease-out;
  position: relative;
  z-index: 1;
  backdrop-filter: blur(10px);
  background: rgba(255, 255, 255, 0.98) !important;
}

/* 表单分区 */
.form-section {
  margin-bottom: 32px;
  padding: 24px;
  background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
  border-radius: 16px;
  border: 1px solid #e8e8e8;
  transition: all 0.3s ease;
}

.form-section:hover {
  box-shadow: 0 8px 24px rgba(102, 126, 234, 0.15);
  transform: translateY(-2px);
}

.section-header {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 2px solid #667eea;
}

.section-icon {
  font-size: 24px;
  margin-right: 12px;
}

.section-title {
  font-size: 18px;
  font-weight: 600;
  color: #333;
}

/* 表单标签 */
.form-label {
  font-size: 15px;
  font-weight: 500;
  color: #555;
}

/* 自定义输入框 */
.custom-input :deep(.ant-input),
.custom-input :deep(.ant-picker),
.custom-input :deep(.ant-time-picker) {
  border-radius: 12px;
  border: 2px solid #e8e8e8;
  transition: all 0.3s ease;
}

.custom-input :deep(.ant-input:hover),
.custom-input :deep(.ant-picker:hover),
.custom-input :deep(.ant-time-picker:hover) {
  border-color: #667eea;
}

.custom-input :deep(.ant-input:focus),
.custom-input :deep(.ant-picker-focused),
.custom-input :deep(.ant-time-picker-focused) {
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* 自定义选择框 */
.custom-select :deep(.ant-select-selector) {
  border-radius: 12px !important;
  border: 2px solid #e8e8e8 !important;
  transition: all 0.3s ease;
}

.custom-select:hover :deep(.ant-select-selector) {
  border-color: #667eea !important;
}

.custom-select :deep(.ant-select-focused .ant-select-selector) {
  border-color: #667eea !important;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1) !important;
}

/* 技能标签 */
.skill-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.requirement-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.custom-checkbox-group {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  width: 100%;
}

.skill-tag :deep(.ant-checkbox-wrapper),
.requirement-tag :deep(.ant-checkbox-wrapper) {
  margin: 0 !important;
  padding: 8px 16px;
  border: 2px solid #e8e8e8;
  border-radius: 20px;
  transition: all 0.3s ease;
  background: white;
  font-size: 14px;
}

.skill-tag :deep(.ant-checkbox-wrapper:hover),
.requirement-tag :deep(.ant-checkbox-wrapper:hover) {
  border-color: #667eea;
  background: #f5f7ff;
}

.skill-tag :deep(.ant-checkbox-wrapper-checked),
.requirement-tag :deep(.ant-checkbox-wrapper-checked) {
  border-color: #667eea;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

/* 自定义文本域 */
.custom-textarea :deep(.ant-input) {
  border-radius: 12px;
  border: 2px solid #e8e8e8;
  transition: all 0.3s ease;
}

.custom-textarea :deep(.ant-input:hover) {
  border-color: #667eea;
}

.custom-textarea :deep(.ant-input:focus) {
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* 提交按钮 */
.submit-button {
  height: 56px;
  border-radius: 28px;
  font-size: 18px;
  font-weight: 600;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  box-shadow: 0 8px 24px rgba(102, 126, 234, 0.4);
  transition: all 0.3s ease;
}

.submit-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 32px rgba(102, 126, 234, 0.5);
}

.submit-button:active {
  transform: translateY(0);
}

.button-icon {
  margin-right: 8px;
  font-size: 20px;
}

/* 加载容器 */
.loading-container {
  text-align: center;
  padding: 24px;
  background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
  border-radius: 16px;
  border: 2px dashed #667eea;
}

.loading-status {
  margin-top: 16px;
  color: #667eea;
  font-size: 18px;
  font-weight: 500;
}

/* 动画 */
@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>