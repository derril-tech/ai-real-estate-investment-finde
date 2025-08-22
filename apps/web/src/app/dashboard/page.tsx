import Link from 'next/link';
import { ChartBarIcon, MapIcon, DocumentTextIcon, CalculatorIcon, BellIcon } from '@heroicons/react/24/outline';

// TODO: Replace with actual components when they're created
export default function DashboardPage() {
    const stats = [
        { name: 'Properties Analyzed', value: '1,234', change: '+12%', changeType: 'positive' },
        { name: 'Deals in Pipeline', value: '56', change: '+8%', changeType: 'positive' },
        { name: 'Avg. IRR', value: '14.2%', change: '+2.1%', changeType: 'positive' },
        { name: 'Avg. Cap Rate', value: '6.8%', change: '-0.3%', changeType: 'negative' },
    ];

    const recentProperties = [
        {
            id: 'prop_1',
            address: '123 Main St, Austin, TX',
            price: 450000,
            capRate: 6.8,
            dscr: 1.48,
            status: 'Under Review',
            image: '/api/placeholder/300/200'
        },
        {
            id: 'prop_2',
            address: '456 Oak Ave, Dallas, TX',
            price: 380000,
            capRate: 7.2,
            dscr: 1.35,
            status: 'Underwriting',
            image: '/api/placeholder/300/200'
        },
        {
            id: 'prop_3',
            address: '789 Pine St, Houston, TX',
            price: 520000,
            capRate: 6.1,
            dscr: 1.62,
            status: 'Offer Ready',
            image: '/api/placeholder/300/200'
        }
    ];

    const quickActions = [
        {
            name: 'Search Properties',
            description: 'Find new investment opportunities',
            href: '/properties/search',
            icon: MapIcon,
            color: 'bg-blue-500'
        },
        {
            name: 'Run Underwriting',
            description: 'Analyze property financials',
            href: '/underwriting/new',
            icon: CalculatorIcon,
            color: 'bg-green-500'
        },
        {
            name: 'Upload Documents',
            description: 'Process T12, rent rolls, OMs',
            href: '/documents/upload',
            icon: DocumentTextIcon,
            color: 'bg-purple-500'
        },
        {
            name: 'View Analytics',
            description: 'Market trends and insights',
            href: '/analytics',
            icon: ChartBarIcon,
            color: 'bg-orange-500'
        }
    ];

    return (
        <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
            <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 py-8">
                {/* Header */}
                <div className="mb-8">
                    <h1 className="text-3xl font-bold text-gray-900 dark:text-white">
                        Dashboard
                    </h1>
                    <p className="mt-2 text-gray-600 dark:text-gray-300">
                        Welcome back! Here's what's happening with your real estate investments.
                    </p>
                </div>

                {/* Stats Grid */}
                <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4 mb-8">
                    {stats.map((stat) => (
                        <div key={stat.name} className="card p-6">
                            <div className="flex items-center justify-between">
                                <div>
                                    <p className="text-sm font-medium text-gray-600 dark:text-gray-400">
                                        {stat.name}
                                    </p>
                                    <p className="text-2xl font-semibold text-gray-900 dark:text-white">
                                        {stat.value}
                                    </p>
                                </div>
                                <div className={`text-sm ${stat.changeType === 'positive'
                                        ? 'text-green-600 dark:text-green-400'
                                        : 'text-red-600 dark:text-red-400'
                                    }`}>
                                    {stat.change}
                                </div>
                            </div>
                        </div>
                    ))}
                </div>

                {/* Quick Actions */}
                <div className="mb-8">
                    <h2 className="text-xl font-semibold text-gray-900 dark:text-white mb-4">
                        Quick Actions
                    </h2>
                    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
                        {quickActions.map((action) => (
                            <Link
                                key={action.name}
                                href={action.href}
                                className="card p-6 hover:shadow-lg transition-shadow cursor-pointer"
                            >
                                <div className="flex items-center">
                                    <div className={`p-3 rounded-lg ${action.color}`}>
                                        <action.icon className="h-6 w-6 text-white" />
                                    </div>
                                    <div className="ml-4">
                                        <h3 className="text-lg font-medium text-gray-900 dark:text-white">
                                            {action.name}
                                        </h3>
                                        <p className="text-sm text-gray-600 dark:text-gray-400">
                                            {action.description}
                                        </p>
                                    </div>
                                </div>
                            </Link>
                        ))}
                    </div>
                </div>

                {/* Recent Properties */}
                <div className="mb-8">
                    <div className="flex items-center justify-between mb-4">
                        <h2 className="text-xl font-semibold text-gray-900 dark:text-white">
                            Recent Properties
                        </h2>
                        <Link
                            href="/properties"
                            className="text-sm font-medium text-primary-600 dark:text-primary-400 hover:text-primary-500"
                        >
                            View all
                        </Link>
                    </div>
                    <div className="grid grid-cols-1 gap-6 lg:grid-cols-3">
                        {recentProperties.map((property) => (
                            <div key={property.id} className="card overflow-hidden">
                                <div className="aspect-property bg-gray-200 dark:bg-gray-700">
                                    <div className="w-full h-full flex items-center justify-center text-gray-500 dark:text-gray-400">
                                        Property Image
                                    </div>
                                </div>
                                <div className="p-6">
                                    <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-2">
                                        {property.address}
                                    </h3>
                                    <div className="grid grid-cols-2 gap-4 mb-4">
                                        <div>
                                            <p className="text-sm text-gray-600 dark:text-gray-400">Price</p>
                                            <p className="text-lg font-semibold text-gray-900 dark:text-white">
                                                ${property.price.toLocaleString()}
                                            </p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-600 dark:text-gray-400">Cap Rate</p>
                                            <p className="text-lg font-semibold text-gray-900 dark:text-white">
                                                {property.capRate}%
                                            </p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-600 dark:text-gray-400">DSCR</p>
                                            <p className="text-lg font-semibold text-gray-900 dark:text-white">
                                                {property.dscr}
                                            </p>
                                        </div>
                                        <div>
                                            <p className="text-sm text-gray-600 dark:text-gray-400">Status</p>
                                            <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${property.status === 'Offer Ready'
                                                    ? 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
                                                    : property.status === 'Underwriting'
                                                        ? 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200'
                                                        : 'bg-gray-100 text-gray-800 dark:bg-gray-900 dark:text-gray-200'
                                                }`}>
                                                {property.status}
                                            </span>
                                        </div>
                                    </div>
                                    <Link
                                        href={`/properties/${property.id}`}
                                        className="btn btn-primary w-full"
                                    >
                                        View Details
                                    </Link>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>

                {/* Notifications */}
                <div>
                    <div className="flex items-center justify-between mb-4">
                        <h2 className="text-xl font-semibold text-gray-900 dark:text-white">
                            Recent Notifications
                        </h2>
                        <button className="text-sm font-medium text-primary-600 dark:text-primary-400 hover:text-primary-500">
                            Mark all as read
                        </button>
                    </div>
                    <div className="card p-6">
                        <div className="space-y-4">
                            <div className="flex items-start space-x-3">
                                <BellIcon className="h-5 w-5 text-blue-500 mt-0.5" />
                                <div className="flex-1">
                                    <p className="text-sm text-gray-900 dark:text-white">
                                        New property matching your criteria: <strong>123 Main St, Austin, TX</strong>
                                    </p>
                                    <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
                                        2 hours ago
                                    </p>
                                </div>
                            </div>
                            <div className="flex items-start space-x-3">
                                <BellIcon className="h-5 w-5 text-green-500 mt-0.5" />
                                <div className="flex-1">
                                    <p className="text-sm text-gray-900 dark:text-white">
                                        Underwriting analysis complete for <strong>456 Oak Ave, Dallas, TX</strong>
                                    </p>
                                    <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
                                        4 hours ago
                                    </p>
                                </div>
                            </div>
                            <div className="flex items-start space-x-3">
                                <BellIcon className="h-5 w-5 text-purple-500 mt-0.5" />
                                <div className="flex-1">
                                    <p className="text-sm text-gray-900 dark:text-white">
                                        IC memo generated for <strong>789 Pine St, Houston, TX</strong>
                                    </p>
                                    <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
                                        1 day ago
                                    </p>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
