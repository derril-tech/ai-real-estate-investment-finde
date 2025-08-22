import React from 'react';
import { Metadata } from 'next';

export const metadata: Metadata = {
    title: 'Properties - YieldScout AI',
    description: 'Search and discover investment properties with AI-powered analysis',
};

export default function PropertiesPage() {
    return (
        <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
            {/* Page Header */}
            <div className="bg-white dark:bg-gray-800 shadow-sm">
                <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
                    <div className="flex items-center justify-between">
                        <div>
                            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
                                Deal Map & Property Search
                            </h1>
                            <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                                Find, filter, and analyze investment properties with geospatial intelligence
                            </p>
                        </div>
                        <div className="flex items-center space-x-3">
                            <button className="btn btn-outline">
                                Saved Searches
                            </button>
                            <button className="btn btn-primary">
                                Create Alert
                            </button>
                        </div>
                    </div>
                </div>
            </div>

            <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
                <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
                    {/* Filters Sidebar */}
                    <div className="lg:col-span-1">
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm p-6">
                            <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
                                Search Filters
                            </h3>

                            {/* Location Filter */}
                            <div className="mb-6">
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                                    Location
                                </label>
                                <input
                                    type="text"
                                    placeholder="City, ZIP, or draw on map"
                                    className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                />
                            </div>

                            {/* Property Type */}
                            <div className="mb-6">
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                                    Property Type
                                </label>
                                <select className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white">
                                    <option value="">All Types</option>
                                    <option value="single_family">Single Family</option>
                                    <option value="multi_family">Multi Family</option>
                                    <option value="condo">Condo</option>
                                    <option value="commercial">Commercial</option>
                                </select>
                            </div>

                            {/* Price Range */}
                            <div className="mb-6">
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                                    Price Range
                                </label>
                                <div className="grid grid-cols-2 gap-2">
                                    <input
                                        type="number"
                                        placeholder="Min"
                                        className="px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                    />
                                    <input
                                        type="number"
                                        placeholder="Max"
                                        className="px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                    />
                                </div>
                            </div>

                            {/* Investment Metrics */}
                            <div className="mb-6">
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                                    Target Cap Rate
                                </label>
                                <div className="grid grid-cols-2 gap-2">
                                    <input
                                        type="number"
                                        placeholder="Min %"
                                        step="0.1"
                                        className="px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                    />
                                    <input
                                        type="number"
                                        placeholder="Max %"
                                        step="0.1"
                                        className="px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                    />
                                </div>
                            </div>

                            {/* DSCR Filter */}
                            <div className="mb-6">
                                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                                    Min DSCR
                                </label>
                                <input
                                    type="number"
                                    placeholder="1.25"
                                    step="0.1"
                                    className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white"
                                />
                            </div>

                            {/* Map Layers Toggle */}
                            <div className="mb-6">
                                <h4 className="text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">
                                    Map Layers
                                </h4>
                                <div className="space-y-2">
                                    <label className="flex items-center">
                                        <input type="checkbox" className="mr-2" />
                                        <span className="text-sm text-gray-600 dark:text-gray-400">Schools</span>
                                    </label>
                                    <label className="flex items-center">
                                        <input type="checkbox" className="mr-2" />
                                        <span className="text-sm text-gray-600 dark:text-gray-400">Transit</span>
                                    </label>
                                    <label className="flex items-center">
                                        <input type="checkbox" className="mr-2" />
                                        <span className="text-sm text-gray-600 dark:text-gray-400">Crime</span>
                                    </label>
                                    <label className="flex items-center">
                                        <input type="checkbox" className="mr-2" />
                                        <span className="text-sm text-gray-600 dark:text-gray-400">Flood Risk</span>
                                    </label>
                                </div>
                            </div>

                            <button className="w-full btn btn-primary">
                                Search Properties
                            </button>
                        </div>
                    </div>

                    {/* Map and Results */}
                    <div className="lg:col-span-3">
                        <div className="bg-white dark:bg-gray-800 rounded-lg shadow-sm overflow-hidden">
                            {/* Map Placeholder */}
                            <div className="h-96 bg-gray-100 dark:bg-gray-700 flex items-center justify-center">
                                <div className="text-center">
                                    <div className="w-16 h-16 bg-primary-100 dark:bg-primary-900 rounded-lg flex items-center justify-center mx-auto mb-4">
                                        <svg className="w-8 h-8 text-primary-600 dark:text-primary-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17.657 16.657L13.414 20.9a1.998 1.998 0 01-2.827 0l-4.244-4.243a8 8 0 1111.314 0z" />
                                            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 11a3 3 0 11-6 0 3 3 0 016 0z" />
                                        </svg>
                                    </div>
                                    <h3 className="text-lg font-medium text-gray-900 dark:text-white">Interactive Property Map</h3>
                                    <p className="text-sm text-gray-500 dark:text-gray-400 mt-1">
                                        Polygon draw, geospatial layers, and real-time property data
                                    </p>
                                    <p className="text-xs text-gray-400 dark:text-gray-500 mt-2">
                                        🚧 Mapbox integration coming soon
                                    </p>
                                </div>
                            </div>

                            {/* Results List */}
                            <div className="p-6 border-t border-gray-200 dark:border-gray-700">
                                <div className="flex items-center justify-between mb-4">
                                    <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                                        Properties Found
                                    </h3>
                                    <div className="flex items-center space-x-2">
                                        <span className="text-sm text-gray-500 dark:text-gray-400">Sort by:</span>
                                        <select className="text-sm border border-gray-300 dark:border-gray-600 rounded-md bg-white dark:bg-gray-700 text-gray-900 dark:text-white px-2 py-1">
                                            <option>Best Match</option>
                                            <option>Price: Low to High</option>
                                            <option>Price: High to Low</option>
                                            <option>Cap Rate</option>
                                            <option>DSCR</option>
                                        </select>
                                    </div>
                                </div>

                                {/* Sample Property Cards */}
                                <div className="space-y-4">
                                    {[1, 2, 3].map((i) => (
                                        <div key={i} className="border border-gray-200 dark:border-gray-700 rounded-lg p-4 hover:shadow-md transition-shadow">
                                            <div className="flex items-start justify-between">
                                                <div className="flex-1">
                                                    <div className="flex items-center space-x-3 mb-2">
                                                        <h4 className="text-lg font-medium text-gray-900 dark:text-white">
                                                            Sample Property {i}
                                                        </h4>
                                                        <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200">
                                                            Grade A
                                                        </span>
                                                    </div>
                                                    <p className="text-sm text-gray-600 dark:text-gray-400 mb-3">
                                                        123 Main St, Sample City, ST 12345
                                                    </p>
                                                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
                                                        <div>
                                                            <span className="text-gray-500 dark:text-gray-400">Price:</span>
                                                            <span className="ml-1 font-medium text-gray-900 dark:text-white">$250,000</span>
                                                        </div>
                                                        <div>
                                                            <span className="text-gray-500 dark:text-gray-400">Cap Rate:</span>
                                                            <span className="ml-1 font-medium text-gray-900 dark:text-white">8.5%</span>
                                                        </div>
                                                        <div>
                                                            <span className="text-gray-500 dark:text-gray-400">DSCR:</span>
                                                            <span className="ml-1 font-medium text-gray-900 dark:text-white">1.42</span>
                                                        </div>
                                                        <div>
                                                            <span className="text-gray-500 dark:text-gray-400">CoC Return:</span>
                                                            <span className="ml-1 font-medium text-gray-900 dark:text-white">12.3%</span>
                                                        </div>
                                                    </div>
                                                </div>
                                                <div className="flex flex-col space-y-2 ml-4">
                                                    <button className="btn btn-primary btn-sm">
                                                        View Details
                                                    </button>
                                                    <button className="btn btn-outline btn-sm">
                                                        Run Comps
                                                    </button>
                                                </div>
                                            </div>
                                        </div>
                                    ))}
                                </div>

                                <div className="mt-6 text-center">
                                    <p className="text-sm text-gray-500 dark:text-gray-400 mb-4">
                                        Showing 3 of 247 properties
                                    </p>
                                    <button className="btn btn-outline">
                                        Load More Properties
                                    </button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
