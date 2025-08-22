import Link from 'next/link';
import { CheckIcon, StarIcon, UserGroupIcon, ChartBarIcon, ShieldCheckIcon, CogIcon } from '@heroicons/react/24/outline';

export default function AboutPage() {
    const features = [
        {
            name: 'AI-Powered Analysis',
            description: 'Advanced machine learning models provide accurate valuations and market insights.',
            icon: ChartBarIcon,
        },
        {
            name: 'Multi-Source Data',
            description: 'Comprehensive data from MLS, public records, and proprietary sources.',
            icon: CogIcon,
        },
        {
            name: 'Team Collaboration',
            description: 'Built for teams with role-based access and shared workspaces.',
            icon: UserGroupIcon,
        },
        {
            name: 'Security & Compliance',
            description: 'Enterprise-grade security with SOC2 compliance and data encryption.',
            icon: ShieldCheckIcon,
        },
    ];

    const testimonials = [
        {
            content: "YieldScout AI has transformed our investment process. We can now analyze 10x more properties in a fraction of the time.",
            author: "Sarah Johnson",
            title: "Managing Director",
            company: "Real Estate Capital Partners",
            rating: 5,
        },
        {
            content: "The AI-powered comp analysis is incredibly accurate. It's like having a team of experienced analysts working 24/7.",
            author: "Michael Chen",
            title: "Investment Manager",
            company: "Urban Development Fund",
            rating: 5,
        },
        {
            content: "The underwriting automation saves us hours per deal. The IC memos are professional and comprehensive.",
            author: "Emily Rodriguez",
            title: "Senior Analyst",
            company: "Metro Investment Group",
            rating: 5,
        },
    ];

    const stats = [
        { label: 'Properties Analyzed', value: '50,000+' },
        { label: 'Active Users', value: '2,500+' },
        { label: 'Markets Covered', value: '150+' },
        { label: 'Accuracy Rate', value: '95%' },
    ];

    return (
        <div className="min-h-screen bg-white dark:bg-gray-900">
            {/* Hero Section */}
            <div className="relative bg-gradient-to-br from-primary-50 to-primary-100 dark:from-primary-950 dark:to-primary-900 py-20 lg:py-32">
                <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
                    <div className="text-center">
                        <h1 className="text-4xl lg:text-6xl font-bold text-gray-900 dark:text-white mb-6">
                            About YieldScout AI
                        </h1>
                        <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
                            We're revolutionizing real estate investment with AI-powered insights,
                            helping investors make data-driven decisions faster and more accurately.
                        </p>
                    </div>
                </div>
            </div>

            {/* Mission Section */}
            <div className="py-20">
                <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
                    <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
                        <div>
                            <h2 className="text-3xl font-bold text-gray-900 dark:text-white mb-6">
                                Our Mission
                            </h2>
                            <p className="text-lg text-gray-600 dark:text-gray-300 mb-6">
                                To democratize access to institutional-grade real estate investment analysis
                                by combining cutting-edge AI with comprehensive market data.
                            </p>
                            <p className="text-lg text-gray-600 dark:text-gray-300 mb-8">
                                We believe that every investor deserves access to the same level of analysis
                                that large institutions use to make billion-dollar decisions.
                            </p>
                            <Link
                                href="/contact"
                                className="btn btn-primary btn-lg"
                            >
                                Get Started
                            </Link>
                        </div>
                        <div className="bg-gray-100 dark:bg-gray-800 rounded-lg p-8">
                            <div className="grid grid-cols-2 gap-6">
                                {stats.map((stat) => (
                                    <div key={stat.label} className="text-center">
                                        <div className="text-3xl font-bold text-primary-600 dark:text-primary-400 mb-2">
                                            {stat.value}
                                        </div>
                                        <div className="text-sm text-gray-600 dark:text-gray-400">
                                            {stat.label}
                                        </div>
                                    </div>
                                ))}
                            </div>
                        </div>
                    </div>
                </div>
            </div>

            {/* Features Section */}
            <div className="py-20 bg-gray-50 dark:bg-gray-800">
                <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
                    <div className="text-center mb-16">
                        <h2 className="text-3xl font-bold text-gray-900 dark:text-white mb-4">
                            Why Choose YieldScout AI?
                        </h2>
                        <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
                            Our platform combines the best of AI technology with deep real estate expertise
                            to deliver unmatched investment insights.
                        </p>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
                        {features.map((feature) => (
                            <div key={feature.name} className="text-center">
                                <div className="w-16 h-16 bg-primary-100 dark:bg-primary-900 rounded-lg flex items-center justify-center mx-auto mb-4">
                                    <feature.icon className="w-8 h-8 text-primary-600 dark:text-primary-400" />
                                </div>
                                <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                                    {feature.name}
                                </h3>
                                <p className="text-gray-600 dark:text-gray-300">
                                    {feature.description}
                                </p>
                            </div>
                        ))}
                    </div>
                </div>
            </div>

            {/* Testimonials Section */}
            <div className="py-20">
                <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
                    <div className="text-center mb-16">
                        <h2 className="text-3xl font-bold text-gray-900 dark:text-white mb-4">
                            What Our Users Say
                        </h2>
                        <p className="text-xl text-gray-600 dark:text-gray-300">
                            Join thousands of real estate professionals who trust YieldScout AI
                        </p>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
                        {testimonials.map((testimonial, index) => (
                            <div key={index} className="card p-6">
                                <div className="flex items-center mb-4">
                                    {[...Array(testimonial.rating)].map((_, i) => (
                                        <StarIcon key={i} className="w-5 h-5 text-yellow-400 fill-current" />
                                    ))}
                                </div>
                                <p className="text-gray-600 dark:text-gray-300 mb-4">
                                    "{testimonial.content}"
                                </p>
                                <div>
                                    <div className="font-semibold text-gray-900 dark:text-white">
                                        {testimonial.author}
                                    </div>
                                    <div className="text-sm text-gray-600 dark:text-gray-400">
                                        {testimonial.title}, {testimonial.company}
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </div>

            {/* CTA Section */}
            <div className="py-20 bg-primary-600 dark:bg-primary-700">
                <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 text-center">
                    <h2 className="text-3xl font-bold text-white mb-4">
                        Ready to Transform Your Investment Process?
                    </h2>
                    <p className="text-xl text-primary-100 mb-8 max-w-2xl mx-auto">
                        Join thousands of real estate professionals who are already using
                        YieldScout AI to find better deals faster.
                    </p>
                    <div className="flex flex-col sm:flex-row gap-4 justify-center">
                        <Link
                            href="/signup"
                            className="btn bg-white text-primary-600 hover:bg-gray-100 btn-lg"
                        >
                            Start Free Trial
                        </Link>
                        <Link
                            href="/demo"
                            className="btn btn-outline border-white text-white hover:bg-white hover:text-primary-600 btn-lg"
                        >
                            Schedule Demo
                        </Link>
                    </div>
                </div>
            </div>
        </div>
    );
}
