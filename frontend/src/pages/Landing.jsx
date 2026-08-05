import React from 'react'
import { Link } from 'react-router-dom'

export default function Landing(){
  return (
    <div className="min-h-screen bg-slate-900 text-white font-sans overflow-hidden">
      {/* Background gradients */}
      <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[1000px] h-[500px] opacity-30 pointer-events-none">
        <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-600 blur-[100px] rounded-full mix-blend-screen animate-fade-in-up" style={{animationDuration: '2s'}}></div>
      </div>

      <nav className="relative z-10 flex items-center justify-between px-8 py-6 max-w-7xl mx-auto">
        <div className="text-2xl font-bold tracking-tight flex items-center gap-2">
          <span className="text-blue-500">❖</span> ResumeAI
        </div>
        <div className="space-x-6">
          <Link to="/login" className="text-slate-300 hover:text-white font-medium transition">Log In</Link>
          <Link to="/register" className="px-5 py-2.5 bg-blue-600 hover:bg-blue-500 text-white rounded-full font-medium transition shadow-lg shadow-blue-500/30">Get Started</Link>
        </div>
      </nav>

      <main className="relative z-10 flex flex-col items-center justify-center pt-20 pb-32 px-4 text-center max-w-5xl mx-auto animate-fade-in-up">
        <div className="inline-block mb-6 px-4 py-1.5 rounded-full border border-slate-700 bg-slate-800/50 backdrop-blur-sm text-sm font-medium text-slate-300">
          ✨ Powered by Gemini 1.5 Flash
        </div>
        <h1 className="text-5xl md:text-7xl font-extrabold tracking-tight mb-8 leading-tight">
          Optimize your resume for <br/>
          <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-purple-500">
            ATS and Recruiters
          </span>
        </h1>
        <p className="text-lg md:text-xl text-slate-400 mb-12 max-w-2xl leading-relaxed">
          Upload your resume and get an instant AI-powered review. We detect missing skills, analyze your ATS score, and give you actionable feedback to land your dream job.
        </p>
        
        <div className="flex gap-4 mb-24">
          <Link to="/register" className="px-8 py-4 bg-white text-slate-900 hover:bg-slate-100 rounded-full font-bold text-lg transition shadow-xl">
            Analyze Resume for Free
          </Link>
        </div>

        <div className="grid md:grid-cols-3 gap-8 w-full text-left">
          <FeatureCard 
            icon="🎯"
            title="ATS Compatibility"
            desc="Find out exactly how applicant tracking systems parse your resume and get a score out of 100."
          />
          <FeatureCard 
            icon="🧠"
            title="AI Gap Analysis"
            desc="Paste a job description and let Gemini AI tell you exactly which skills you're missing."
          />
          <FeatureCard 
            icon="✍️"
            title="Actionable Feedback"
            desc="Get specific, line-by-line suggestions to improve your bullet points and quantify your impact."
          />
        </div>
      </main>
    </div>
  )
}

function FeatureCard({ icon, title, desc }) {
  return (
    <div className="p-6 rounded-2xl bg-slate-800/50 border border-slate-700 backdrop-blur-sm hover:border-blue-500/50 transition duration-300">
      <div className="text-3xl mb-4">{icon}</div>
      <h3 className="text-xl font-bold text-white mb-2">{title}</h3>
      <p className="text-slate-400 leading-relaxed">{desc}</p>
    </div>
  )
}
