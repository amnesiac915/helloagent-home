<template>
  <div class="result-container">
    <!-- 页面头部 -->
    <div class="page-header">
      <a-button class="back-button" size="large" @click="goBack">
        ← 返回首页
      </a-button>
      <a-space size="middle">
        <a-button v-if="!editMode" @click="toggleEditMode" type="default">
          ✏️ 编辑服务计划
        </a-button>
        <a-button v-else @click="saveChanges" type="primary">
          💾 保存修改
        </a-button>
        <a-button v-if="editMode" @click="cancelEdit" type="default">
          ❌ 取消编辑
        </a-button>

        <!-- 导出按钮 -->
        <a-dropdown v-if="!editMode">
          <template #overlay>
            <a-menu>
              <a-menu-item key="image" @click="exportAsImage">
                📷 导出为图片
              </a-menu-item>
              <a-menu-item key="pdf" @click="exportAsPDF">
                📄 导出为PDF
              </a-menu-item>
            </a-menu>
          </template>
          <a-button type="default">
            📥 导出计划 <DownOutlined />
          </a-button>
        </a-dropdown>

        <!-- 创建订单按钮 -->
        <a-button v-if="!editMode" @click="createOrder" type="primary" :loading="orderLoading">
          📋 创建订单
        </a-button>
      </a-space>
    </div>

    <div v-if="servicePlan" class="content-wrapper">
      <!-- 侧边导航 -->
      <div class="side-nav">
        <a-affix :offset-top="80">
          <a-menu mode="inline" :selected-keys="[activeSection]" @click="scrollToSection">
            <a-menu-item key="overview">
              <span>📋 服务概览</span>
            </a-menu-item>
            <a-menu-item key="company" v-if="recommendedCompany">
              <span>🏢 推荐公司</span>
            </a-menu-item>
            <!-- 在侧边导航中添加天气菜单项 -->
            <a-menu-item key="weather" v-if="servicePlan?.weather_info">
              <span>🌤️ 天气信息</span>
            </a-menu-item>
            <a-menu-item key="workers">
              <span>👷 工作人员</span>
            </a-menu-item>
            <a-menu-item key="items">
              <span>📝 服务项目</span>
            </a-menu-item>
            <a-menu-item key="cost">
              <span>💰 费用明细</span>
            </a-menu-item>
          </a-menu>
        </a-affix>
      </div>

      <!-- 主内容区 -->
      <div class="main-content">
        <!-- 服务概览 -->
        <a-card id="overview" :title="`${servicePlan.service_type}计划`" :bordered="false" class="overview-card">
          <div class="overview-content">
            <a-row :gutter="24">
              <a-col :span="8">
                <div class="info-item">
                  <span class="info-label">📍 服务地址</span>
                  <span class="info-value">{{ servicePlan.address }}</span>
                </div>
              </a-col>
              <a-col :span="8">
                <div class="info-item">
                  <span class="info-label">⏰ 服务时间</span>
                  <span class="info-value">{{ servicePlan.service_date }} {{ servicePlan.service_time }}</span>
                </div>
              </a-col>
              <a-col :span="8">
                <div class="info-item">
                  <span class="info-label">⏱️ 预计完成</span>
                  <span class="info-value">{{ servicePlan.estimated_completion_time }}</span>
                </div>
              </a-col>
            </a-row>
            <div class="suggestions">
              <span class="suggestions-label">💡 服务建议:</span>
              <span class="suggestions-value">{{ servicePlan.suggestions }}</span>
            </div>
          </div>
        </a-card>

        <!-- 推荐家政公司 -->
        <a-card id="company" title="🏢 推荐家政公司" :bordered="false" class="company-card" v-if="recommendedCompany">
          <div class="company-content">
            <a-row :gutter="24">
              <a-col :span="16">
                <div class="company-info">
                  <h3 class="company-name">{{ recommendedCompany.company_name }}</h3>
                  <div class="company-details">
                    <div class="detail-item">
                      <span class="detail-label">📍 地址:</span>
                      <span class="detail-value">{{ recommendedCompany.address }}</span>
                    </div>
                    <div class="detail-item">
                      <span class="detail-label">📞 电话:</span>
                      <span class="detail-value">{{ recommendedCompany.contact_phone }}</span>
                    </div>
                    <div class="detail-item">
                      <span class="detail-label">🕒 营业时间:</span>
                      <span class="detail-value">{{ recommendedCompany.business_hours }}</span>
                    </div>
                    <div class="detail-item">
                      <span class="detail-label">⭐ 评分:</span>
                      <span class="detail-value">{{ recommendedCompany.rating }}/5.0</span>
                    </div>
                    <div class="detail-item">
                      <span class="detail-label">📏 距离:</span>
                      <span class="detail-value">{{ recommendedCompany.distance }}</span>
                    </div>
                  </div>
                  <div class="company-description">
                    <p>{{ recommendedCompany.description }}</p>
                  </div>
                </div>
              </a-col>
              <a-col :span="8">
                <div class="company-services">
                  <h4>提供的服务:</h4>
                  <div class="service-tags">
                    <a-tag
                      v-for="service in recommendedCompany.services"
                      :key="service"
                      color="blue"
                      class="service-tag"
                    >
                      {{ service }}
                    </a-tag>
                  </div>
                  <div class="company-actions">
                    <a-button type="primary" size="large" class="contact-button">
                      📞 立即联系
                    </a-button>
                    <a-button size="large" class="navigate-button">
                      🗺️ 导航前往
                    </a-button>
                  </div>
                </div>
              </a-col>
            </a-row>
          </div>
        </a-card>
        <!-- 天气信息 -->
        <a-card id="weather" title="🌤️ 天气信息" :bordered="false" class="weather-card" v-if="servicePlan?.weather_info">
          <div class="weather-content">
            <a-row :gutter="24">
              <a-col :span="8">
                <div class="weather-main">
                  <div class="weather-icon">
                    <span v-if="servicePlan.weather_info.weather.includes('晴')">☀️</span>
                    <span v-else-if="servicePlan.weather_info.weather.includes('雨')">🌧️</span>
                    <span v-else-if="servicePlan.weather_info.weather.includes('云')">☁️</span>
                    <span v-else-if="servicePlan.weather_info.weather.includes('雪')">❄️</span>
                    <span v-else>🌤️</span>
                  </div>
                  <div class="weather-temp">
                    {{ servicePlan.weather_info.temperature }}
                  </div>
                  <div class="weather-desc">
                    {{ servicePlan.weather_info.weather }}
                  </div>
                </div>
              </a-col>
              <a-col :span="8">
                <div class="weather-details">
                  <div class="detail-item">
                    <span class="detail-label">📍 城市:</span>
                    <span class="detail-value">{{ servicePlan.weather_info.city }}</span>
                  </div>
                  <div class="detail-item">
                    <span class="detail-label">💧 湿度:</span>
                    <span class="detail-value">{{ servicePlan.weather_info.humidity }}</span>
                  </div>
                  <div class="detail-item">
                    <span class="detail-label">🌬️ 风力:</span>
                    <span class="detail-value">{{ servicePlan.weather_info.wind }}</span>
                  </div>
                </div>
              </a-col>
              <a-col :span="8">
                <div class="weather-impact">
                  <h4>📋 天气影响和建议:</h4>
                  <p>{{ servicePlan.weather_info.weather_impact }}</p>
                </div>
              </a-col>
            </a-row>
          </div>
        </a-card>
        <!-- 工作人员 -->
        <a-card id="workers" title="👷 推荐工作人员" :bordered="false" class="workers-card">
          <a-list
            :data-source="servicePlan.workers"
            :grid="{ gutter: 16, column: 2 }"
          >
            <template #renderItem="{ item, index }">
              <a-list-item>
                <a-card size="small" class="worker-card">
                  <template #title>
                    <div class="worker-header">
                      <span class="worker-name">{{ item.name }}</span>
                      <span class="worker-rating">⭐ {{ item.rating }}</span>
                    </div>
                  </template>

                  <!-- 工作人员基本信息 -->
                  <div class="worker-info">
                    <div class="worker-basic">
                      <span class="worker-gender">{{ item.gender }}</span>
                      <span class="worker-age">{{ item.age }}岁</span>
                      <span class="worker-experience">{{ item.experience }}年经验</span>
                    </div>

                    <!-- 技能标签 -->
                    <div class="worker-skills">
                      <a-tag
                        v-for="skill in item.skills"
                        :key="skill"
                        color="blue"
                        class="skill-tag"
                      >
                        {{ skill }}
                      </a-tag>
                    </div>

                    <!-- 详细描述 -->
                    <p class="worker-description">{{ item.description }}</p>

                    <!-- 统计信息 -->
                    <div class="worker-stats">
                      <div class="stat-item">
                        <span class="stat-label">时薪</span>
                        <span class="stat-value">¥{{ item.hourly_rate }}</span>
                      </div>
                      <div class="stat-item">
                        <span class="stat-label">距离</span>
                        <span class="stat-value">{{ item.distance?.toFixed(1) }}km</span>
                      </div>
                      <div class="stat-item">
                        <span class="stat-label">完成订单</span>
                        <span class="stat-value">{{ item.completed_orders }}</span>
                      </div>
                    </div>
                  </div>
                </a-card>
              </a-list-item>
            </template>
          </a-list>
        </a-card>

        <!-- 服务项目 -->
        <a-card id="items" title="📝 服务项目明细" :bordered="false" class="items-card">
          <a-collapse v-model:activeKey="activeItems" accordion>
            <a-collapse-panel
              v-for="(item, index) in servicePlan.service_items"
              :key="index"
            >
              <template #header>
                <div class="item-header">
                  <span class="item-title">{{ item.name }}</span>
                  <span class="item-cost">¥{{ item.cost }}</span>
                </div>
              </template>

              <!-- 项目详情 -->
              <div class="item-details">
                <div class="detail-row">
                  <span class="detail-label">项目描述:</span>
                  <span class="detail-value">{{ item.description }}</span>
                </div>
                <div class="detail-row">
                  <span class="detail-label">预计时长:</span>
                  <span class="detail-value">{{ item.duration }}分钟</span>
                </div>

                <!-- 所需材料 -->
                <div class="materials-section" v-if="item.materials.length > 0">
                  <h4>🧰 所需材料:</h4>
                  <ul class="materials-list">
                    <li v-for="material in item.materials" :key="material">
                      {{ material }}
                    </li>
                  </ul>
                </div>

                <!-- 注意事项 -->
                <div class="precautions-section" v-if="item.precautions.length > 0">
                  <h4>⚠️ 注意事项:</h4>
                  <ul class="precautions-list">
                    <li v-for="precaution in item.precautions" :key="precaution">
                      {{ precaution }}
                    </li>
                  </ul>
                </div>
              </div>
            </a-collapse-panel>
          </a-collapse>
        </a-card>

        <!-- 费用明细 -->
        <a-card id="cost" title="💰 费用明细" :bordered="false" class="cost-card">
          <div class="cost-breakdown">
            <div class="cost-item">
              <span class="cost-label">人工费用</span>
              <span class="cost-value">¥{{ servicePlan.labor_cost }}</span>
            </div>
            <div class="cost-item">
              <span class="cost-label">材料费用</span>
              <span class="cost-value">¥{{ servicePlan.materials_cost }}</span>
            </div>
            <div v-if="servicePlan.emergency_fee > 0" class="cost-item">
              <span class="cost-label">加急费用</span>
                      <span class="cost-value">¥{{ servicePlan.emergency_fee }}</span>
            </div>
          </div>
          <a-divider />
          <div class="cost-total">
            <span class="total-label">总计</span>
            <span class="total-value">¥{{ servicePlan.total_cost }}</span>
          </div>
        </a-card>
      </div>
    </div>

    <a-empty v-else description="没有找到服务计划数据">
      <template #image>
        <div style="font-size: 80px;">🏠</div>
      </template>
      <template #description>
        <span style="color: #999;">暂无服务计划数据,请先创建服务计划</span>
      </template>
      <a-button type="primary" @click="goBack">返回首页创建计划</a-button>
    </a-empty>

    <!-- 回到顶部按钮 -->
    <a-back-top :visibility-height="300">
      <div class="back-top-button">
        ↑
      </div>
    </a-back-top>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import { message } from 'ant-design-vue'
import { DownOutlined } from '@ant-design/icons-vue'
import html2canvas from 'html2canvas'
import jsPDF from 'jspdf'
import { createOrder } from '@/services/api'
import type { ServicePlan, OrderInfo, CompanyInfo } from '@/types'

const router = useRouter()
const servicePlan = ref<ServicePlan | null>(null)
const recommendedCompany = ref<CompanyInfo | null>(null)
const editMode = ref(false)
const originalPlan = ref<ServicePlan | null>(null)
const activeSection = ref('overview')
const activeItems = ref<number[]>([0]) // 默认展开第一个项目
const orderLoading = ref(false) // 添加订单加载状态

onMounted(() => {
  const data = sessionStorage.getItem('servicePlan')
  if (data) {
    const resultData = JSON.parse(data)
    // 现在数据直接从服务计划中获取推荐公司
    servicePlan.value = resultData.service_plan
    recommendedCompany.value = resultData.service_plan.recommended_company || null
    console.log('加载的服务计划:', servicePlan.value)
    console.log('加载的推荐公司:', recommendedCompany.value)
  }
})

const goBack = () => {
  router.push('/')
}

// 滚动到指定区域
const scrollToSection = ({ key }: { key: string }) => {
  activeSection.value = key
  const element = document.getElementById(key)
  if (element) {
    element.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
}

// 切换编辑模式
const toggleEditMode = () => {
  editMode.value = true
  // 保存原始数据用于取消编辑
  originalPlan.value = JSON.parse(JSON.stringify(servicePlan.value))
  message.info('进入编辑模式')
}

// 保存修改
const saveChanges = () => {
  editMode.value = false
  // 更新sessionStorage
  if (servicePlan.value) {
    const resultData = {
      service_plan: servicePlan.value,
      recommended_company: recommendedCompany.value
    }
    sessionStorage.setItem('servicePlan', JSON.stringify(resultData))
  }
  message.success('修改已保存')
}

// 取消编辑
const cancelEdit = () => {
  if (originalPlan.value) {
    servicePlan.value = JSON.parse(JSON.stringify(originalPlan.value))
  }
  editMode.value = false
  message.info('已取消编辑')
}

// 创建订单
const createOrder = async () => {
  if (!servicePlan.value) return

  orderLoading.value = true

  try {
    message.loading({ content: '正在创建订单...', key: 'order', duration: 0 })

    const response = await createOrder(servicePlan.value)
    console.log('创建订单响应:', response)

    // 检查响应结构，确保包含 success 字段
    if (response && typeof response.success !== 'undefined') {
      if (response.success && response.data) {
        // 保存订单信息
        sessionStorage.setItem('orderInfo', JSON.stringify(response.data))

        message.success({ content: '订单创建成功!', key: 'order' })

        // 可以跳转到订单详情页面
        setTimeout(() => {
          message.info('订单已创建，工作人员将尽快联系您确认')
        }, 1000)
      } else {
        message.error({ content: response.message || '创建订单失败', key: 'order' })
      }
    } else {
      // 如果响应结构不符合预期，但数据存在，也认为创建成功
      if (response.data) {
        sessionStorage.setItem('orderInfo', JSON.stringify(response.data))
        message.success({ content: '订单创建成功!', key: 'order' })
        setTimeout(() => {
          message.info('订单已创建，工作人员将尽快联系您确认')
        }, 1000)
      } else {
        message.error({ content: '创建订单失败: 响应格式错误', key: 'order' })
      }
    }
  } catch (error: any) {
    console.error('创建订单失败:', error)
    message.error({ content: `创建订单失败: ${error.message}`, key: 'order' })
  } finally {
    orderLoading.value = false
  }
}

// 导出为图片
const exportAsImage = async () => {
  try {
    message.loading({ content: '正在生成图片...', key: 'export', duration: 0 })

    const element = document.querySelector('.main-content') as HTMLElement
    if (!element) {
      throw new Error('未找到内容元素')
    }

    const canvas = await html2canvas(element, {
      backgroundColor: '#f5f7fa',
      scale: 2,
      logging: false,
      useCORS: true
    })

    const link = document.createElement('a')
    link.download = `家政服务计划_${servicePlan.value?.service_type}_${new Date().getTime()}.png`
    link.href = canvas.toDataURL('image/png')
    link.click()

    message.success({ content: '图片导出成功!', key: 'export' })
  } catch (error: any) {
    console.error('导出图片失败:', error)
    message.error({ content: `导出图片失败: ${error.message}`, key: 'export' })
  }
}

// 导出为PDF
const exportAsPDF = async () => {
  try {
    message.loading({ content: '正在生成PDF...', key: 'export', duration: 0 })

    const element = document.querySelector('.main-content') as HTMLElement
    if (!element) {
      throw new Error('未找到内容元素')
    }

    const canvas = await html2canvas(element, {
      backgroundColor: '#f5f7fa',
      scale: 2,
      logging: false,
      useCORS: true
    })

    const imgData = canvas.toDataURL('image/png')
    const pdf = new jsPDF({
      orientation: 'portrait',
      unit: 'mm',
      format: 'a4'
    })

    const imgWidth = 210 // A4宽度(mm)
    const imgHeight = (canvas.height * imgWidth) / canvas.width

    // 如果内容高度超过一页,分页处理
    let heightLeft = imgHeight
    let position = 0

    pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight)
    heightLeft -= 297 // A4高度

    while (heightLeft > 0) {
      position = heightLeft - imgHeight
      pdf.addPage()
      pdf.addImage(imgData, 'PNG', 0, position, imgWidth, imgHeight)
      heightLeft -= 297
    }

    pdf.save(`家政服务计划_${servicePlan.value?.service_type}_${new Date().getTime()}.pdf`)

    message.success({ content: 'PDF导出成功!', key: 'export' })
  } catch (error: any) {
    console.error('导出PDF失败:', error)
    message.error({ content: `导出PDF失败: ${error.message}`, key: 'export' })
  }
}
</script>

<style scoped>
.result-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  padding: 40px 20px;
}

.page-header {
  max-width: 1200px;
  margin: 0 auto 30px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  animation: fadeInDown 0.6s ease-out;
}

.back-button {
  border-radius: 8px;
  font-weight: 500;
}

/* 内容布局 */
.content-wrapper {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  gap: 24px;
}

.side-nav {
  width: 200px;
  flex-shrink: 0;
}

.side-nav :deep(.ant-menu) {
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  background: white;
}

.side-nav :deep(.ant-menu-item) {
  margin: 4px 8px;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.side-nav :deep(.ant-menu-item-selected) {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.side-nav :deep(.ant-menu-item:hover) {
  background: rgba(102, 126, 234, 0.1);
}

.main-content {
  flex: 1;
  min-width: 0;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 卡片样式优化 */
:deep(.ant-card) {
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  animation: fadeInUp 0.6s ease-out;
}

:deep(.ant-card:hover) {
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
}

:deep(.ant-card-head) {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white !important;
  border-radius: 12px 12px 0 0;
  font-weight: 600;
}

:deep(.ant-card-head-title) {
  color: white !important;
  font-size: 18px;
}

/* 服务概览卡片 */
.overview-card {
  margin-bottom: 0;
}

.overview-content {
  padding: 8px 0;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 4px;
  margin-bottom: 16px;
}

.info-label {
  font-size: 14px;
  font-weight: 600;
  color: #666;
}

.info-value {
  font-size: 16px;
  color: #333;
  font-weight: 500;
}

.suggestions {
  margin-top: 16px;
  padding: 16px;
  background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
  border-radius: 8px;
  border-left: 4px solid #1976d2;
}

.suggestions-label {
  font-weight: 600;
  color: #1976d2;
  margin-right: 8px;
}

.suggestions-value {
  color: #333;
  line-height: 1.6;
}

/* 推荐公司卡片 */
.company-card {
  margin-bottom: 0;
}

.company-content {
  padding: 16px 0;
}

.company-name {
  font-size: 24px;
  font-weight: 700;
  color: #333;
  margin-bottom: 16px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.company-details {
  margin-bottom: 16px;
}

.detail-item {
  display: flex;
  margin-bottom: 8px;
  align-items: center;
}

.detail-label {
  font-weight: 600;
  color: #666;
  min-width: 100px;
  margin-right: 8px;
}

.detail-value {
  color: #333;
  flex: 1;
}

.company-description {
  padding: 16px;
  background: #f8f9fa;
  border-radius: 8px;
  border-left: 4px solid #28a745;
}

.company-description p {
  margin: 0;
  color: #555;
  line-height: 1.6;
}

.company-services {
  padding: 16px;
  background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
  border-radius: 12px;
  border: 1px solid #e8e8e8;
}

.company-services h4 {
  margin-bottom: 12px;
  color: #333;
  font-weight: 600;
}

.service-tags {
  margin-bottom: 20px;
}

.service-tag {
  margin: 4px;
  font-size: 12px;
  padding: 4px 8px;
  border-radius: 16px;
}

.company-actions {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.contact-button,
.navigate-button {
  height: 44px;
  border-radius: 8px;
  font-weight: 600;
}

.contact-button {
  background: linear-gradient(135deg, #28a745 0%, #20c997 100%);
  border: none;
}

.navigate-button {
  background: linear-gradient(135deg, #6c757d 0%, #adb5bd 100%);
  border: none;
  color: white;
}

/* 工作人员卡片 */
.workers-card {
  margin-bottom: 0;
}

.worker-card {
  transition: all 0.3s ease;
  border: 1px solid #e8e8e8;
}

.worker-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15);
}

.worker-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.worker-name {
  font-size: 18px;
  font-weight: 600;
  color: #333;
}

.worker-rating {
  color: #ffc107;
  font-weight: 600;
}

.worker-info {
  margin-top: 12px;
}

.worker-basic {
  display: flex;
  gap: 12px;
  margin-bottom: 12px;
  font-size: 14px;
  color: #666;
}

.worker-gender,
.worker-age,
.worker-experience {
  padding: 2px 8px;
  background: #f5f5f5;
  border-radius: 12px;
}

.worker-skills {
  margin-bottom: 12px;
}

.skill-tag {
  margin: 2px 4px 2px 0;
  font-size: 12px;
}

.worker-description {
  font-size: 14px;
  color: #666;
  line-height: 1.5;
  margin-bottom: 12px;
}

.worker-stats {
  display: flex;
  justify-content: space-between;
  padding-top: 12px;
  border-top: 1px solid #f0f0f0;
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-label {
  font-size: 12px;
  color: #999;
  margin-bottom: 4px;
}

.stat-value {
  font-size: 16px;
  font-weight: 600;
  color: #1890ff;
}

/* 服务项目卡片 */
.items-card {
  margin-bottom: 0;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
}

.item-title {
  font-size: 16px;
  font-weight: 600;
  color: #333;
}

.item-cost {
  font-size: 18px;
  font-weight: 700;
  color: #1890ff;
}

.item-details {
  padding: 16px;
  background: #fafafa;
  border-radius: 8px;
}

.detail-row {
  display: flex;
  margin-bottom: 12px;
}

.detail-label {
  font-weight: 600;
  color: #666;
  min-width: 100px;
}

.detail-value {
  color: #333;
  flex: 1;
}

.materials-section,
.precautions-section {
  margin-top: 16px;
}

.materials-section h4,
.precautions-section h4 {
  margin-bottom: 8px;
  color: #333;
}

.materials-list,
.precautions-list {
  margin-left: 20px;
  color: #666;
}

.materials-list li,
.precautions-list li {
  margin-bottom: 4px;
  line-height: 1.5;
}

/* 费用明细卡片 */
.cost-card {
  margin-bottom: 0;
}

.cost-breakdown {
  margin-bottom: 16px;
}

.cost-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #f0f0f0;
}

.cost-item:last-child {
  border-bottom: none;
}

.cost-label {
  font-size: 16px;
  color: #666;
}

.cost-value {
  font-size: 16px;
  font-weight: 600;
  color: #333;
}

.cost-total {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 8px;
  color: white;
}

.total-label {
  font-size: 18px;
  font-weight: 600;
}

.total-value {
  font-size: 28px;
  font-weight: 700;
}

/* Collapse样式 */
:deep(.ant-collapse) {
  border: none;
  background: transparent;
}

:deep(.ant-collapse-item) {
  margin-bottom: 16px;
  border: 1px solid #e8e8e8;
  border-radius: 12px;
  overflow: hidden;
}

:deep(.ant-collapse-header) {
  background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
  padding: 16px 20px !important;
  font-weight: 600;
}

:deep(.ant-collapse-content) {
  border-top: 1px solid #e8e8e8;
}

:deep(.ant-collapse-content-box) {
  padding: 0;
}

/* 回到顶部按钮 */
.back-top-button {
  width: 50px;
  height: 50px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  font-weight: bold;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  cursor: pointer;
  transition: all 0.3s ease;
}

.back-top-button:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 16px rgba(0, 0, 0, 0.4);
}

/* 动画 */
@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

/* 响应式设计 */
@media (max-width: 768px) {
  .result-container {
    padding: 20px 10px;
  }

  .page-header {
    flex-direction: column;
    gap: 16px;
  }

  .content-wrapper {
    flex-direction: column;
  }

  .side-nav {
    width: 100%;
    margin-bottom: 20px;
  }

  .company-content .ant-row {
    flex-direction: column;
  }

  .company-content .ant-col {
    width: 100%;
  }
}
/* 天气信息卡片 */
.weather-card {
  margin-bottom: 0;
}

.weather-content {
  padding: 16px 0;
}

.weather-main {
  text-align: center;
  padding: 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 12px;
  color: white;
}

.weather-icon {
  font-size: 48px;
  margin-bottom: 8px;
}

.weather-temp {
  font-size: 32px;
  font-weight: 700;
  margin-bottom: 4px;
}

.weather-desc {
  font-size: 16px;
  opacity: 0.9;
}

.weather-details {
  padding: 20px;
}

.detail-item {
  display: flex;
  justify-content: space-between;
  margin-bottom: 12px;
  padding: 8px 0;
  border-bottom: 1px solid #f0f0f0;
}

.detail-item:last-child {
  border-bottom: none;
}

.detail-label {
  font-weight: 600;
  color: #666;
}

.detail-value {
  color: #333;
  font-weight: 500;
}

.weather-impact {
  padding: 20px;
  background: #e3f2fd;
  border-radius: 12px;
  border-left: 4px solid #1976d2;
}

.weather-impact h4 {
  margin-bottom: 8px;
  color: #1976d2;
}

.weather-impact p {
  margin: 0;
  color: #333;
  line-height: 1.6;
}
</style>