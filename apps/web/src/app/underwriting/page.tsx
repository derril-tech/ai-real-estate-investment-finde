import React from 'react';
import { Metadata } from 'next';

export const metadata: Metadata = {
    title: 'Underwriting Workbench - YieldScout AI',
    description: 'Comprehensive property underwriting and financial analysis',
};

export default function UnderwritingPage() {
    return (
        <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
            {/* Page Header */}
            <div className="bg-white dark:bg-gray-800 shadow-sm">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
                    <div className="flex items-center justify-between">
                        <div>
                            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
                                Underwriting Workbench
                            </h1>
                            <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                                Comprehensive financial modeling and investment analysis
                            </p>
                        </div>
                        <div className="flex items-center space-x-3">
                            <button className="btn btn-outline">
                                Load Template
                            </button>
                            <button className="btn btn-secondary">
                                Save Scenario
                            </button>
                            <button className="btn btn-primary">
                                Generate Report
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
                    {/* Input Panel */}
                    <div className="xl:col-span-1 space-y-6">
                        {/* Property Info */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                Property Information
                            </h3>
                            <div className="space-y-4">
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                        Property Address
                                    </label>
                                    <input
                                        type="text"
                                        placeholder="123 Main St, City, ST"
                                        className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                    />
                                </div>
                                <div className="grid grid-cols-2 gap-3">
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Purchase Price
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="$250,000"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Square Feet
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="1,200"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* Financing */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                Financing Structure
                            </h3>
                            <div className="space-y-4">
                                <div className="grid grid-cols-2 gap-3">
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Down Payment %
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="25"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Interest Rate %
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="7.5"
                                            step="0.1"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                </div>
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                        Loan Term (Years)
                                    </label>
                                    <select className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white">
                                        <option value="30">30 Years</option>
                                        <option value="25">25 Years</option>
                                        <option value="20">20 Years</option>
                                        <option value="15">15 Years</option>
                                    </select>
                                </div>
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                        Loan Type
                                    </label>
                                    <select className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white">
                                        <option value="conventional">Conventional</option>
                                        <option value="portfolio">Portfolio</option>
                                        <option value="dscr">DSCR Loan</option>
                                        <option value="bridge">Bridge Loan</option>
                                    </select>
                                </div>
                            </div>
                        </div>

                        {/* Income */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                Income Assumptions
                            </h3>
                            <div className="space-y-4">
                                <div>
                                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                        Monthly Rent
                                    </label>
                                    <input
                                        type="number"
                                        placeholder="$1,800"
                                        className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                    />
                                </div>
                                <div className="grid grid-cols-2 gap-3">
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Vacancy Rate %
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="5"
                                            step="0.1"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Rent Growth %
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="3"
                                            step="0.1"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* Expenses */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                Operating Expenses
                            </h3>
                            <div className="space-y-4">
                                <div className="grid grid-cols-2 gap-3">
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Property Taxes
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="$2,400"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Insurance
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="$800"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                </div>
                                <div className="grid grid-cols-2 gap-3">
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Maintenance %
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="5"
                                            step="0.1"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                    <div>
                                        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                                            Management %
                                        </label>
                                        <input
                                            type="number"
                                            placeholder="8"
                                            step="0.1"
                                            className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                        />
                                    </div>
                                </div>
                            </div>
                        </div>

                        <button className="w-full btn btn-primary">
                            Run Analysis
                        </button>
                    </div>

                    {/* Results Panel */}
                    <div className="xl:col-span-2 space-y-6">
                        {/* Key Metrics */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                Investment Metrics
                            </h3>
                            <div className="grid grid-cols-2 lg:grid-cols-4 gap-6">
                                <div className="text-center">
                                    <div className="text-3xl font-bold text-green-600 dark:text-green-400">8.5%</div>
                                    <div className="text-sm text-gray-500 dark:text-gray-400 mt-1">Cap Rate</div>
                                </div>
                                <div className="text-center">
                                    <div className="text-3xl font-bold text-blue-600 dark:text-blue-400">12.3%</div>
                                    <div className="text-sm text-gray-500 dark:text-gray-400 mt-1">CoC Return</div>
                                </div>
                                <div className="text-center">
                                    <div className="text-3xl font-bold text-purple-600 dark:text-purple-400">1.42</div>
                                    <div className="text-sm text-gray-500 dark:text-gray-400 mt-1">DSCR</div>
                                </div>
                                <div className="text-center">
                                    <div className="text-3xl font-bold text-orange-600 dark:text-orange-400">14.7%</div>
                                    <div className="text-sm text-gray-500 dark:text-gray-400 mt-1">IRR</div>
                                </div>
                            </div>
                        </div>

                        {/* Cash Flow Chart Placeholder */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                10-Year Cash Flow Projection
                            </h3>
                            <div className="h-64 bg-gray-100 dark:bg-gray-700 rounded-lg flex items-center justify-center">
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-primary-100 dark:bg-primary-900 rounded-lg flex items-center justify-center mx-auto mb-4">
                                        <svg className="w-8 h-8 text-primary-600 dark:text-primary-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" />
                                        </svg>
                                    </div>
                                    <h4 className="text-lg font-medium text-gray-900 dark:text-white">Cash Flow Waterfall</h4>
                                    <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">
                                        Year-by-year income, expenses, and net cash flow
                                    </p>
                                    <p className="text-xs text-gray-400 dark:text-gray-500 mt-2">
                                        🚧 Recharts integration coming soon
                                    </p>
                                </div>
                            </div>
                        </div>

                        {/* Scenario Analysis */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <div className="flex items-center justify-between mb-4">
                                <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                                    Scenario Analysis
                                </h3>
                                <button className="btn btn-outline btn-sm">
                                    Add Scenario
                                </button>
                            </div>
                            <div className="space-y-3">
                                <div className="flex items-center justify-between p-3 border border-gray-200 dark:border-gray-600 rounded-lg">
                                    <div>
                                        <span className="font-medium text-gray-900 dark:text-white">Base Case</span>
                                        <span className="ml-2 text-sm text-gray-500 dark:text-gray-400">Current assumptions</span>
                                    </div>
                                    <div className="flex items-center space-x-4 text-sm">
                                        <span className="text-gray-600 dark:text-gray-400">CoC: 12.3%</span>
                                        <span className="text-gray-600 dark:text-gray-400">IRR: 14.7%</span>
                                        <button className="text-primary-600 dark:text-primary-400 hover:underline">View</button>
                                    </div>
                                </div>
                                <div className="flex items-center justify-between p-3 border border-gray-200 dark:border-gray-600 rounded-lg">
                                    <div>
                                        <span className="font-medium text-gray-900 dark:text-white">Conservative</span>
                                        <span className="ml-2 text-sm text-gray-500 dark:text-gray-400">Higher vacancy, lower rent growth</span>
                                    </div>
                                    <div className="flex items-center space-x-4 text-sm">
                                        <span className="text-gray-600 dark:text-gray-400">CoC: 9.8%</span>
                                        <span className="text-gray-600 dark:text-gray-400">IRR: 11.2%</span>
                                        <button className="text-primary-600 dark:text-primary-400 hover:underline">View</button>
                                    </div>
                                </div>
                                <div className="flex items-center justify-between p-3 border border-gray-200 dark:border-gray-600 rounded-lg">
                                    <div>
                                        <span className="font-medium text-gray-900 dark:text-white">Optimistic</span>
                                        <span className="ml-2 text-sm text-gray-500 dark:text-gray-400">Lower vacancy, higher rent growth</span>
                                    </div>
                                    <div className="flex items-center space-x-4 text-sm">
                                        <span className="text-gray-600 dark:text-gray-400">CoC: 15.1%</span>
                                        <span className="text-gray-600 dark:text-gray-400">IRR: 18.3%</span>
                                        <button className="text-primary-600 dark:text-primary-400 hover:underline">View</button>
                                    </div>
                                </div>
                            </div>
                        </div>

                        {/* Sensitivity Analysis */}
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                Sensitivity Analysis
                            </h3>
                            <div className="h-48 bg-gray-100 dark:bg-gray-700 rounded-lg flex items-center justify-center">
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-primary-100 dark:bg-primary-900 rounded-lg flex items-center justify-center mx-auto mb-4">
                                        <svg className="w-8 h-8 text-primary-600 dark:text-primary-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6" />
                                        </svg>
                                    </div>
                                    <h4 className="text-lg font-medium text-gray-900 dark:text-white">Monte Carlo Analysis</h4>
                                    <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">
                                        Impact of key variables on returns
                                    </p>
                                    <p className="text-xs text-gray-400 dark:text-gray-500 mt-2">
                                        🚧 Coming soon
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
