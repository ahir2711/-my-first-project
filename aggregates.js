// L3 Aggregates - MongoDB Version
db.orders.aggregate([
  { $match: { status: "Completed" } },
  { $group: { _id: "$region", total_orders: { $sum: 1 }, total_revenue: { $sum: { $multiply: ["$quantity", "$unit_price"] } } } },
  { $match: { total_revenue: { $gt: 1000 } } }
])