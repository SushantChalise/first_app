export default function Home() {
  return (
    <div className="space-y-12">
      {/* Hero Section */}
      <section className="text-center py-20 bg-gradient-to-r from-nepal-blue to-nepal-red text-white rounded-lg">
        <h1 className="text-5xl font-bold mb-4">
          Nepal Intelligence Platform
        </h1>
        <p className="text-xl mb-8">
          Transform fragmented information into actionable insights
        </p>
        <div className="space-x-4">
          <button className="bg-white text-nepal-blue px-6 py-3 rounded-lg font-semibold hover:bg-gray-100">
            Get Started
          </button>
          <button className="bg-transparent border-2 border-white px-6 py-3 rounded-lg font-semibold hover:bg-white hover:text-nepal-blue">
            Learn More
          </button>
        </div>
      </section>

      {/* Features Section */}
      <section>
        <h2 className="text-3xl font-bold mb-8 text-center">Platform Features</h2>
        <div className="grid md:grid-cols-3 gap-8">
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <h3 className="text-xl font-bold mb-4">News Aggregation</h3>
            <p className="text-gray-600">
              150+ sources from domestic Nepal and diaspora media worldwide
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <h3 className="text-xl font-bold mb-4">Prediction Market</h3>
            <p className="text-gray-600">
              Three-path scenario modeling for political, economic, and social events
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <h3 className="text-xl font-bold mb-4">Trust Scoring</h3>
            <p className="text-gray-600">
              Multi-factor credibility assessment for all information
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <h3 className="text-xl font-bold mb-4">Public Sentiment</h3>
            <p className="text-gray-600">
              Dynamic polling and consensus finding on key issues
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <h3 className="text-xl font-bold mb-4">Migration Intelligence</h3>
            <p className="text-gray-600">
              Real-time tracking of migration flows and impact analysis
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <h3 className="text-xl font-bold mb-4">Historical Threading</h3>
            <p className="text-gray-600">
              Connect events over time to understand patterns and precedents
            </p>
          </div>
        </div>
      </section>

      {/* Stats Section */}
      <section className="bg-gray-100 p-12 rounded-lg">
        <h2 className="text-3xl font-bold mb-8 text-center">Platform Goals</h2>
        <div className="grid md:grid-cols-4 gap-8 text-center">
          <div>
            <div className="text-4xl font-bold text-nepal-blue mb-2">175K</div>
            <div className="text-gray-600">Diaspora Users (Year 1)</div>
          </div>
          <div>
            <div className="text-4xl font-bold text-nepal-blue mb-2">40%</div>
            <div className="text-gray-600">Daily Active Usage</div>
          </div>
          <div>
            <div className="text-4xl font-bold text-nepal-blue mb-2">65%</div>
            <div className="text-gray-600">Prediction Accuracy</div>
          </div>
          <div>
            <div className="text-4xl font-bold text-nepal-blue mb-2">$1M+</div>
            <div className="text-gray-600">Annual Revenue</div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="text-center py-12">
        <h2 className="text-3xl font-bold mb-4">Ready to get started?</h2>
        <p className="text-xl text-gray-600 mb-8">
          Join thousands of Nepalis staying connected to their homeland
        </p>
        <button className="bg-nepal-red text-white px-8 py-4 rounded-lg text-lg font-semibold hover:bg-red-700">
          Create Free Account
        </button>
      </section>
    </div>
  )
}
