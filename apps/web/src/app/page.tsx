import Link from 'next/link';
import { ArrowRightIcon, ChartBarIcon, MapIcon, DocumentTextIcon, CalculatorIcon } from '@heroicons/react/24/outline';

// TODO: Replace with actual components when they're created
const HeroSection = () => (
  <section className="relative bg-gradient-to-br from-primary-50 to-primary-100 dark:from-primary-950 dark:to-primary-900 py-20 lg:py-32">
    <div className="container mx-auto px-4">
      <div className="text-center max-w-4xl mx-auto">
        <h1 className="text-4xl lg:text-6xl font-bold text-gray-900 dark:text-white mb-6">
          Find, underwrite, and close{' '}
          <span className="text-primary-600 dark:text-primary-400">high alpha deals</span>
          —faster and with evidence
        </h1>
        <p className="text-xl text-gray-600 dark:text-gray-300 mb-8 max-w-2xl mx-auto">
          AI native investment discovery and underwriting platform for residential and commercial real estate. 
          Reduce time to decision from weeks to hours while improving consistency and auditability.
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link 
            href="/dashboard" 
            className="btn btn-primary btn-lg group"
          >
            Start Finding Deals
            <ArrowRightIcon className="w-5 h-5 ml-2 group-hover:translate-x-1 transition-transform" />
          </Link>
          <Link 
            href="/demo" 
            className="btn btn-outline btn-lg"
          >
            Watch Demo
          </Link>
        </div>
      </div>
    </div>
  </section>
);

const FeaturesSection = () => {
  const features = [
    {
      icon: MapIcon,
      title: 'Multi-Source Deal Sourcing',
      description: 'MLS/RESO, brokerage feeds, off-market uploads, and scraping adapters with policy gating.',
      color: 'text-blue-600'
    },
    {
      icon: ChartBarIcon,
      title: 'Explainable AVM & Rent Estimator',
      description: 'Hybrid AVM with comp RAG, rent comps with seasonality, confidence bands and adjustments.',
      color: 'text-green-600'
    },
    {
      icon: CalculatorIcon,
      title: 'Underwriting Workbench',
      description: 'Cap rate, DSCR, IRR, cash on cash, loan scenarios, taxes, insurance, and rehab modeling.',
      color: 'text-purple-600'
    },
    {
      icon: DocumentTextIcon,
      title: 'Document Intelligence',
      description: 'Parse T12, rent rolls, OMs, inspection reports with line-level citations and KPI extraction.',
      color: 'text-orange-600'
    }
  ];

  return (
    <section className="py-20 bg-white dark:bg-gray-900">
      <div className="container mx-auto px-4">
        <div className="text-center mb-16">
          <h2 className="text-3xl lg:text-4xl font-bold text-gray-900 dark:text-white mb-4">
            Core Capabilities
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
            Everything you need to discover, analyze, and underwrite real estate investments with AI-powered insights.
          </p>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((feature, index) => (
            <div key={index} className="card p-6 hover:shadow-lg transition-shadow">
              <div className={`w-12 h-12 rounded-lg bg-gray-100 dark:bg-gray-800 flex items-center justify-center mb-4`}>
                <feature.icon className={`w-6 h-6 ${feature.color}`} />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                {feature.title}
              </h3>
              <p className="text-gray-600 dark:text-gray-300">
                {feature.description}
              </p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

const StatsSection = () => {
  const stats = [
    { label: 'Deal Screening Throughput', value: '5-10x', description: 'Faster with automated comping' },
    { label: 'Underwriting Cycle Time', value: '80%', description: 'Reduction in processing time' },
    { label: 'IC Packages Generated', value: '< 30 min', description: 'Median time per deal' },
    { label: 'Comp Confidence', value: '±5-8%', description: 'Of verified sale price' }
  ];

  return (
    <section className="py-20 bg-gray-50 dark:bg-gray-800">
      <div className="container mx-auto px-4">
        <div className="text-center mb-16">
          <h2 className="text-3xl lg:text-4xl font-bold text-gray-900 dark:text-white mb-4">
            Proven Results
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300">
            Real metrics from real estate professionals using YieldScout AI
          </p>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {stats.map((stat, index) => (
            <div key={index} className="text-center">
              <div className="text-4xl lg:text-5xl font-bold text-primary-600 dark:text-primary-400 mb-2">
                {stat.value}
              </div>
              <div className="text-lg font-semibold text-gray-900 dark:text-white mb-1">
                {stat.label}
              </div>
              <div className="text-gray-600 dark:text-gray-300">
                {stat.description}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

const CTASection = () => (
  <section className="py-20 bg-primary-600 dark:bg-primary-700">
    <div className="container mx-auto px-4 text-center">
      <h2 className="text-3xl lg:text-4xl font-bold text-white mb-4">
        Ready to Transform Your Investment Process?
      </h2>
      <p className="text-xl text-primary-100 mb-8 max-w-2xl mx-auto">
        Join thousands of real estate professionals who are already using YieldScout AI to find better deals faster.
      </p>
      <div className="flex flex-col sm:flex-row gap-4 justify-center">
        <Link 
          href="/signup" 
          className="btn bg-white text-primary-600 hover:bg-gray-100 btn-lg"
        >
          Start Free Trial
        </Link>
        <Link 
          href="/contact" 
          className="btn btn-outline border-white text-white hover:bg-white hover:text-primary-600 btn-lg"
        >
          Schedule Demo
        </Link>
      </div>
    </div>
  </section>
);

export default function HomePage() {
  return (
    <div className="min-h-screen">
      <HeroSection />
      <FeaturesSection />
      <StatsSection />
      <CTASection />
    </div>
  );
}
