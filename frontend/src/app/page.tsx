import Link from 'next/link';
import { Button } from '@/components/ui/Button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/Card';
import { Badge } from '@/components/ui/Badge';
import { 
  Brain, 
  GraduationCap, 
  BarChart3, 
  Zap, 
  Shield, 
  Users, 
  BookOpen, 
  Target,
  ArrowRight,
  CheckCircle,
  Star,
  Play
} from 'lucide-react';

// Hero section component
function HeroSection() {
  return (
    <section className="relative overflow-hidden bg-gradient-to-br from-primary-50 via-white to-secondary-50 dark:from-primary-950 dark:via-gray-900 dark:to-secondary-950 py-20 lg:py-32">
      {/* Background decoration */}
      <div className="absolute inset-0 bg-grid-pattern opacity-5"></div>
      <div className="absolute top-0 left-0 w-72 h-72 bg-primary-300 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-blob"></div>
      <div className="absolute top-0 right-0 w-72 h-72 bg-secondary-300 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-blob animation-delay-2000"></div>
      <div className="absolute -bottom-8 left-20 w-72 h-72 bg-success-300 rounded-full mix-blend-multiply filter blur-xl opacity-20 animate-blob animation-delay-4000"></div>
      
      <div className="relative container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center max-w-4xl mx-auto">
          {/* Badge */}
          <Badge variant="secondary" className="mb-6 px-4 py-2 text-sm">
            <Star className="w-4 h-4 mr-2" />
            AI-Powered Learning Management System
          </Badge>
          
          {/* Main heading */}
          <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-gray-900 dark:text-white mb-6 leading-tight">
            Teach less admin.{' '}
            <span className="gradient-text">Learn more.</span>
          </h1>
          
          {/* Subtitle */}
          <p className="text-xl sm:text-2xl text-gray-600 dark:text-gray-300 mb-8 max-w-3xl mx-auto leading-relaxed">
            An AI powered LMS that personalizes pathways, automates grading & feedback, 
            and turns every interaction into actionable insight.
          </p>
          
          {/* CTA buttons */}
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center mb-12">
            <Button size="lg" className="group">
              Get Started Free
              <ArrowRight className="ml-2 h-4 w-4 group-hover:translate-x-1 transition-transform" />
            </Button>
            <Button variant="outline" size="lg" className="group">
              <Play className="mr-2 h-4 w-4" />
              Watch Demo
            </Button>
          </div>
          
          {/* Trust indicators */}
          <div className="flex flex-wrap justify-center items-center gap-8 text-sm text-gray-500 dark:text-gray-400">
            <div className="flex items-center">
              <CheckCircle className="w-4 h-4 mr-2 text-success-500" />
              Trusted by 500+ institutions
            </div>
            <div className="flex items-center">
              <CheckCircle className="w-4 h-4 mr-2 text-success-500" />
              SOC 2 Type II Certified
            </div>
            <div className="flex items-center">
              <CheckCircle className="w-4 h-4 mr-2 text-success-500" />
              FERPA & GDPR Compliant
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

// Features section component
function FeaturesSection() {
  const features = [
    {
      icon: Brain,
      title: 'Adaptive Pathways',
      description: 'Auto-generated, mastery-based sequences tuned to learner goals, background, and pace.',
      color: 'text-primary-600'
    },
    {
      icon: Zap,
      title: 'AI Co-Instructor',
      description: 'Generates lessons, quizzes, rubrics, and feedback; aligns to standards/competencies.',
      color: 'text-secondary-600'
    },
    {
      icon: BarChart3,
      title: 'Real-time Learning Graph',
      description: 'Tracks prerequisite mastery and concept drift; flags at-risk learners instantly.',
      color: 'text-success-600'
    },
    {
      icon: Shield,
      title: 'Enterprise Ready',
      description: 'SSO, SCIM, FERPA/GDPR controls, audit trails, multi-tenant isolation.',
      color: 'text-warning-600'
    },
    {
      icon: Users,
      title: 'Human-in-the-Loop',
      description: 'Approval queues, rubric overrides, explainable suggestions, bias checks.',
      color: 'text-error-600'
    },
    {
      icon: Target,
      title: 'Auto Operations',
      description: 'One-click course cloning, auto captioning/transcripts, item banking, versioned content.',
      color: 'text-primary-600'
    }
  ];

  return (
    <section className="py-20 lg:py-32 bg-white dark:bg-gray-900">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 dark:text-white mb-6">
            What Makes AstraLearn AI{' '}
            <span className="gradient-text">Legendary</span>
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
            Built for the modern educational landscape with AI at its core, 
            delivering unprecedented learning outcomes and operational efficiency.
          </p>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => (
            <Card key={index} className="group hover:shadow-lg transition-all duration-300 border-0 shadow-md">
              <CardHeader>
                <div className={`w-12 h-12 rounded-lg bg-gray-100 dark:bg-gray-800 flex items-center justify-center mb-4 group-hover:scale-110 transition-transform`}>
                  <feature.icon className={`w-6 h-6 ${feature.color}`} />
                </div>
                <CardTitle className="text-xl">{feature.title}</CardTitle>
              </CardHeader>
              <CardContent>
                <CardDescription className="text-base leading-relaxed">
                  {feature.description}
                </CardDescription>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </section>
  );
}

// Stats section component
function StatsSection() {
  const stats = [
    { number: '300%', label: 'Performance Improvement', description: 'Outperforms existing solutions' },
    { number: '25%', label: 'Completion Rate Increase', description: 'Higher student engagement' },
    { number: '35%', label: 'Grading Time Reduction', description: 'Automated assessment' },
    { number: '99.9%', label: 'Uptime Guarantee', description: 'Enterprise reliability' }
  ];

  return (
    <section className="py-20 lg:py-32 bg-gradient-to-r from-primary-600 to-secondary-600">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <h2 className="text-3xl sm:text-4xl lg:text-5xl font-bold text-white mb-6">
            Proven Results
          </h2>
          <p className="text-xl text-primary-100 max-w-3xl mx-auto">
            Our AI-powered platform delivers measurable improvements in learning outcomes 
            and operational efficiency across diverse educational institutions.
          </p>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
          {stats.map((stat, index) => (
            <div key={index} className="text-center">
              <div className="text-4xl lg:text-5xl font-bold text-white mb-2">
                {stat.number}
              </div>
              <div className="text-lg font-semibold text-primary-100 mb-1">
                {stat.label}
              </div>
              <div className="text-sm text-primary-200">
                {stat.description}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

// CTA section component
function CTASection() {
  return (
    <section className="py-20 lg:py-32 bg-gray-50 dark:bg-gray-800">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center max-w-4xl mx-auto">
          <h2 className="text-3xl sm:text-4xl lg:text-5xl font-bold text-gray-900 dark:text-white mb-6">
            Ready to Transform Your Learning Experience?
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 mb-8">
            Join hundreds of institutions already using AstraLearn AI to deliver 
            personalized, engaging, and effective learning experiences.
          </p>
          
          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
            <Button size="lg" className="group">
              Start Your Free Trial
              <ArrowRight className="ml-2 h-4 w-4 group-hover:translate-x-1 transition-transform" />
            </Button>
            <Button variant="outline" size="lg">
              Schedule a Demo
            </Button>
          </div>
          
          <p className="text-sm text-gray-500 dark:text-gray-400 mt-6">
            No credit card required • 14-day free trial • Full support included
          </p>
        </div>
      </div>
    </section>
  );
}

// Main page component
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
