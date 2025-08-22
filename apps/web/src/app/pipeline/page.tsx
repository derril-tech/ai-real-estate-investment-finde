import React from 'react';
import { Metadata } from 'next';

export const metadata: Metadata = {
    title: 'Pipeline & Tasks - YieldScout AI',
    description: 'Manage your investment pipeline and due diligence tasks',
};

export default function PipelinePage() {
    return (
        <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
            {/* Page Header */}
            <div className="bg-white dark:bg-gray-800 shadow-sm">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
                    <div className="flex items-center justify-between">
                        <div>
                            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
                                Investment Pipeline
                            </h1>
                            <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                                Track deals through your investment process and manage due diligence
                            </p>
                        </div>
                        <div className="flex items-center space-x-3">
                            <button className="btn btn-outline">
                                Import Deals
                            </button>
                            <button className="btn btn-secondary">
                                Team View
                            </button>
                            <button className="btn btn-primary">
                                Add Property
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                {/* Pipeline Stats */}
                <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
                    <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <div className="w-8 h-8 bg-blue-100 dark:bg-blue-900 rounded-lg flex items-center justify-center">
                                    <svg className="w-5 h-5 text-blue-600 dark:text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v10a2 2 0 002 2h8a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                                    </svg>
                                </div>
                            </div>
                            <div className="ml-4">
                                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">Active Deals</p>
                                <p className="text-2xl font-semibold text-gray-900 dark:text-white">24</p>
                            </div>
                        </div>
                    </div>

                    <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <div className="w-8 h-8 bg-yellow-100 dark:bg-yellow-900 rounded-lg flex items-center justify-center">
                                    <svg className="w-5 h-5 text-yellow-600 dark:text-yellow-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                                    </svg>
                                </div>
                            </div>
                            <div className="ml-4">
                                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">Due Diligence</p>
                                <p className="text-2xl font-semibold text-gray-900 dark:text-white">8</p>
                            </div>
                        </div>
                    </div>

                    <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <div className="w-8 h-8 bg-green-100 dark:bg-green-900 rounded-lg flex items-center justify-center">
                                    <svg className="w-5 h-5 text-green-600 dark:text-green-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                                    </svg>
                                </div>
                            </div>
                            <div className="ml-4">
                                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">Under Contract</p>
                                <p className="text-2xl font-semibold text-gray-900 dark:text-white">3</p>
                            </div>
                        </div>
                    </div>

                    <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                        <div className="flex items-center">
                            <div className="flex-shrink-0">
                                <div className="w-8 h-8 bg-purple-100 dark:bg-purple-900 rounded-lg flex items-center justify-center">
                                    <svg className="w-5 h-5 text-purple-600 dark:text-purple-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1" />
                                    </svg>
                                </div>
                            </div>
                            <div className="ml-4">
                                <p className="text-sm font-medium text-gray-500 dark:text-gray-400">Total Value</p>
                                <p className="text-2xl font-semibold text-gray-900 dark:text-white">$8.4M</p>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Kanban Board */}
                <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm overflow-hidden">
                    <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700">
                        <div className="flex items-center justify-between">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                                Deal Pipeline
                            </h3>
                            <div className="flex items-center space-x-2">
                                <button className="btn btn-outline btn-sm">
                                    Filter
                                </button>
                                <button className="btn btn-outline btn-sm">
                                    Sort
                                </button>
                            </div>
                        </div>
                    </div>

                    <div className="p-6">
                        <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
                            {/* Sourcing Column */}
                            <div className="bg-gray-50 dark:bg-gray-700 rounded-lg p-4">
                                <div className="flex items-center justify-between mb-4">
                                    <h4 className="text-sm font-semibold text-gray-900 dark:text-white">
                                        Sourcing
                                    </h4>
                                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800 dark:bg-gray-600 dark:text-gray-200">
                                        12
                                    </span>
                                </div>
                                <div className="space-y-3">
                                    {[1, 2, 3].map((i) => (
                                        <div key={i} className="bg-white dark:bg-gray-800 rounded-lg p-4 shadow-sm border-l-4 border-gray-400">
                                            <div className="flex items-start justify-between mb-2">
                                                <h5 className="text-sm font-medium text-gray-900 dark:text-white">
                                                    123 Main St #{i}
                                                </h5>
                                                <span className="text-xs text-gray-500 dark:text-gray-400">2d ago</span>
                                            </div>
                                            <p className="text-xs text-gray-600 dark:text-gray-400 mb-2">
                                                Single Family • $250K
                                            </p>
                                            <div className="flex items-center justify-between">
                                                <span className="text-xs font-medium text-green-600 dark:text-green-400">
                                                    8.5% Cap Rate
                                                </span>
                                                <div className="flex -space-x-1">
                                                    <img className="w-5 h-5 rounded-full border border-white dark:border-gray-800" src="/api/placeholder/20/20" alt="Avatar" />
                                                </div>
                                            </div>
                                        </div>
                                    ))}
                                    <button className="w-full p-3 border-2 border-dashed border-gray-300 dark:border-gray-600 rounded-lg text-sm text-gray-500 dark:text-gray-400 hover:border-gray-400 dark:hover:border-gray-500 hover:text-gray-600 dark:hover:text-gray-300">
                                        + Add Property
                                    </button>
                                </div>
                            </div>

                            {/* Analysis Column */}
                            <div className="bg-blue-50 dark:bg-blue-900/20 rounded-lg p-4">
                                <div className="flex items-center justify-between mb-4">
                                    <h4 className="text-sm font-semibold text-gray-900 dark:text-white">
                                        Analysis
                                    </h4>
                                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800 dark:bg-blue-900 dark:text-blue-200">
                                        6
                                    </span>
                                </div>
                                <div className="space-y-3">
                                    {[1, 2].map((i) => (
                                        <div key={i} className="bg-white dark:bg-gray-800 rounded-lg p-4 shadow-sm border-l-4 border-blue-400">
                                            <div className="flex items-start justify-between mb-2">
                                                <h5 className="text-sm font-medium text-gray-900 dark:text-white">
                                                    456 Oak Ave #{i}
                                                </h5>
                                                <span className="text-xs text-gray-500 dark:text-gray-400">1d ago</span>
                                            </div>
                                            <p className="text-xs text-gray-600 dark:text-gray-400 mb-2">
                                                Multi Family • $480K
                                            </p>
                                            <div className="flex items-center justify-between mb-2">
                                                <span className="text-xs font-medium text-green-600 dark:text-green-400">
                                                    12.3% CoC
                                                </span>
                                                <span className="text-xs text-blue-600 dark:text-blue-400">
                                                    Underwriting 75%
                                                </span>
                                            </div>
                                            <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-1.5">
                                                <div className="bg-blue-600 h-1.5 rounded-full" style={{ width: '75%' }}></div>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            </div>

                            {/* Due Diligence Column */}
                            <div className="bg-yellow-50 dark:bg-yellow-900/20 rounded-lg p-4">
                                <div className="flex items-center justify-between mb-4">
                                    <h4 className="text-sm font-semibold text-gray-900 dark:text-white">
                                        Due Diligence
                                    </h4>
                                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200">
                                        4
                                    </span>
                                </div>
                                <div className="space-y-3">
                                    {[1, 2].map((i) => (
                                        <div key={i} className="bg-white dark:bg-gray-800 rounded-lg p-4 shadow-sm border-l-4 border-yellow-400">
                                            <div className="flex items-start justify-between mb-2">
                                                <h5 className="text-sm font-medium text-gray-900 dark:text-white">
                                                    789 Pine St #{i}
                                                </h5>
                                                <span className="text-xs text-gray-500 dark:text-gray-400">3d ago</span>
                                            </div>
                                            <p className="text-xs text-gray-600 dark:text-gray-400 mb-2">
                                                Commercial • $1.2M
                                            </p>
                                            <div className="flex items-center justify-between mb-2">
                                                <span className="text-xs font-medium text-green-600 dark:text-green-400">
                                                    1.35 DSCR
                                                </span>
                                                <span className="text-xs text-red-600 dark:text-red-400">
                                                    2 tasks overdue
                                                </span>
                                            </div>
                                            <div className="flex items-center space-x-1">
                                                <div className="flex -space-x-1">
                                                    <img className="w-5 h-5 rounded-full border border-white dark:border-gray-800" src="/api/placeholder/20/20" alt="Avatar" />
                                                    <img className="w-5 h-5 rounded-full border border-white dark:border-gray-800" src="/api/placeholder/20/20" alt="Avatar" />
                                                </div>
                                                <span className="text-xs text-gray-500 dark:text-gray-400 ml-2">Due: 2 days</span>
                                            </div>
                                        </div>
                                    ))}
                                </div>
                            </div>

                            {/* Under Contract Column */}
                            <div className="bg-green-50 dark:bg-green-900/20 rounded-lg p-4">
                                <div className="flex items-center justify-between mb-4">
                                    <h4 className="text-sm font-semibold text-gray-900 dark:text-white">
                                        Under Contract
                                    </h4>
                                    <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200">
                                        2
                                    </span>
                                </div>
                                <div className="space-y-3">
                                    <div className="bg-white dark:bg-gray-800 rounded-lg p-4 shadow-sm border-l-4 border-green-400">
                                        <div className="flex items-start justify-between mb-2">
                                            <h5 className="text-sm font-medium text-gray-900 dark:text-white">
                                                321 Elm Dr
                                            </h5>
                                            <span className="text-xs text-gray-500 dark:text-gray-400">5d ago</span>
                                        </div>
                                        <p className="text-xs text-gray-600 dark:text-gray-400 mb-2">
                                            Single Family • $320K
                                        </p>
                                        <div className="flex items-center justify-between mb-2">
                                            <span className="text-xs font-medium text-green-600 dark:text-green-400">
                                                15.2% IRR
                                            </span>
                                            <span className="text-xs text-green-600 dark:text-green-400">
                                                Closing: 15 days
                                            </span>
                                        </div>
                                        <div className="flex items-center space-x-1">
                                            <div className="flex -space-x-1">
                                                <img className="w-5 h-5 rounded-full border border-white dark:border-gray-800" src="/api/placeholder/20/20" alt="Avatar" />
                                            </div>
                                            <span className="text-xs text-gray-500 dark:text-gray-400 ml-2">Financing approved</span>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                {/* Tasks Section */}
                <div className="mt-8 bg-white dark:bg-gray-800 rounded-lg shadow-sm">
                    <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700">
                        <div className="flex items-center justify-between">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                                Recent Tasks
                            </h3>
                            <button className="btn btn-primary btn-sm">
                                Create Task
                            </button>
                        </div>
                    </div>
                    <div className="p-6">
                        <div className="space-y-4">
                            {[
                                { task: 'Review inspection report', property: '123 Main St', priority: 'High', due: '2 days', status: 'overdue' },
                                { task: 'Schedule appraisal', property: '456 Oak Ave', priority: 'Medium', due: '5 days', status: 'pending' },
                                { task: 'Upload rent roll', property: '789 Pine St', priority: 'Low', due: '1 week', status: 'completed' },
                            ].map((item, i) => (
                                <div key={i} className="flex items-center justify-between p-4 border border-gray-200 dark:border-gray-600 rounded-lg">
                                    <div className="flex items-center space-x-4">
                                        <input
                                            type="checkbox"
                                            checked={item.status === 'completed'}
                                            className="h-4 w-4 text-primary-600 focus:ring-primary-500 border-gray-300 rounded"
                                        />
                                        <div>
                                            <p className={`text-sm font-medium ${item.status === 'completed' ? 'line-through text-gray-500 dark:text-gray-400' : 'text-gray-900 dark:text-white'}`}>
                                                {item.task}
                                            </p>
                                            <p className="text-xs text-gray-500 dark:text-gray-400">
                                                {item.property}
                                            </p>
                                        </div>
                                    </div>
                                    <div className="flex items-center space-x-4">
                                        <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${item.priority === 'High' ? 'bg-red-100 text-red-800 dark:bg-red-900 dark:text-red-200' :
                                                item.priority === 'Medium' ? 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900 dark:text-yellow-200' :
                                                    'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
                                            }`}>
                                            {item.priority}
                                        </span>
                                        <span className={`text-xs ${item.status === 'overdue' ? 'text-red-600 dark:text-red-400' : 'text-gray-500 dark:text-gray-400'}`}>
                                            Due: {item.due}
                                        </span>
                                        <div className="flex -space-x-1">
                                            <img className="w-6 h-6 rounded-full border border-white dark:border-gray-800" src="/api/placeholder/24/24" alt="Avatar" />
                                        </div>
                                    </div>
                                </div>
                            ))}
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
