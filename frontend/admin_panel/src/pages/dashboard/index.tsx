import React from "react";
import { useApiUrl, useCustom } from "@refinedev/core";
import { Row, Col, Card, Statistic, Typography, Table, Tag } from "antd";
import {
  UserOutlined,
  ShoppingCartOutlined,
  AppstoreOutlined,
  TruckOutlined,
  DollarOutlined,
} from "@ant-design/icons";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
} from "recharts";

const { Title } = Typography;

export const Dashboard: React.FC = () => {
  const apiUrl = useApiUrl();

  const { data: statsData, isLoading: statsLoading } = useCustom({
    url: `${apiUrl}/admin/dashboard/stats`,
    method: "get",
  });

  const { data: activityData, isLoading: activityLoading } = useCustom({
    url: `${apiUrl}/admin/dashboard/recent-activity`,
    method: "get",
  });

  const stats = statsData?.data || {};
  const activity = activityData?.data || {};

  const orderStatusData = [
    { name: "Completed", value: stats.orders?.completed || 0, color: "#52c41a" },
    { name: "Pending", value: stats.orders?.pending || 0, color: "#faad14" },
    { name: "Cancelled", value: stats.orders?.cancelled || 0, color: "#ff4d4f" },
  ];

  const recentOrderColumns = [
    {
      title: "Order #",
      dataIndex: "order_number",
      key: "order_number",
    },
    {
      title: "Customer",
      dataIndex: "customer_name",
      key: "customer_name",
    },
    {
      title: "Amount",
      dataIndex: "total_amount",
      key: "total_amount",
      render: (value: number) => `$${value.toFixed(2)}`,
    },
    {
      title: "Status",
      dataIndex: "status",
      key: "status",
      render: (status: string) => {
        const color = status === "delivered" ? "green" : 
                    status === "pending" ? "orange" : "blue";
        return <Tag color={color}>{status.toUpperCase()}</Tag>;
      },
    },
  ];

  return (
    <div style={{ padding: "24px" }}>
      <Title level={2}>Dashboard</Title>
      
      {/* Stats Cards */}
      <Row gutter={16} style={{ marginBottom: "24px" }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="Total Users"
              value={stats.users?.total || 0}
              prefix={<UserOutlined />}
              valueStyle={{ color: "#3f8600" }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Total Products"
              value={stats.products?.total || 0}
              prefix={<AppstoreOutlined />}
              valueStyle={{ color: "#cf1322" }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Total Orders"
              value={stats.orders?.total || 0}
              prefix={<ShoppingCartOutlined />}
              valueStyle={{ color: "#1890ff" }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Total Revenue"
              value={stats.revenue?.total || 0}
              prefix={<DollarOutlined />}
              precision={2}
              valueStyle={{ color: "#722ed1" }}
            />
          </Card>
        </Col>
      </Row>

      {/* Secondary Stats */}
      <Row gutter={16} style={{ marginBottom: "24px" }}>
        <Col span={6}>
          <Card>
            <Statistic
              title="Active Users"
              value={stats.users?.active || 0}
              suffix={`/ ${stats.users?.total || 0}`}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Farmers"
              value={stats.users?.farmers || 0}
              valueStyle={{ color: "#52c41a" }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Customers"
              value={stats.users?.customers || 0}
              valueStyle={{ color: "#1890ff" }}
            />
          </Card>
        </Col>
        <Col span={6}>
          <Card>
            <Statistic
              title="Delivery Agents"
              value={stats.users?.delivery_agents || 0}
              valueStyle={{ color: "#722ed1" }}
            />
          </Card>
        </Col>
      </Row>

      {/* Charts */}
      <Row gutter={16} style={{ marginBottom: "24px" }}>
        <Col span={16}>
          <Card title="Order Status Distribution">
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={orderStatusData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {orderStatusData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </Card>
        </Col>
        <Col span={8}>
          <Card title="Delivery Stats">
            <Statistic
              title="Total Deliveries"
              value={stats.deliveries?.total || 0}
              prefix={<TruckOutlined />}
              style={{ marginBottom: "16px" }}
            />
            <Statistic
              title="Active Deliveries"
              value={stats.deliveries?.active || 0}
              valueStyle={{ color: "#faad14" }}
              style={{ marginBottom: "16px" }}
            />
            <Statistic
              title="Completed Deliveries"
              value={stats.deliveries?.completed || 0}
              valueStyle={{ color: "#52c41a" }}
            />
          </Card>
        </Col>
      </Row>

      {/* Recent Activity */}
      <Row gutter={16}>
        <Col span={24}>
          <Card title="Recent Orders">
            <Table
              dataSource={activity.recent_orders || []}
              columns={recentOrderColumns}
              pagination={{ pageSize: 5 }}
              loading={activityLoading}
              rowKey="id"
            />
          </Card>
        </Col>
      </Row>
    </div>
  );
};
