# AstraLearn AI - Frontend

The Next.js 14 frontend application for AstraLearn AI, a self-optimizing learning management system.

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ 
- npm or yarn
- Git

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/astralearn-ai/ai-powered-learning-management-system.git
   cd ai-powered-learning-management-system/frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Set up environment variables**
   ```bash
   cp env.example .env.local
   # Edit .env.local with your configuration
   ```

4. **Start the development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

5. **Open your browser**
   Navigate to [http://localhost:3000](http://localhost:3000)

## 🛠️ Development

### Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run type-check` - Run TypeScript type checking
- `npm run test` - Run tests
- `npm run test:watch` - Run tests in watch mode
- `npm run test:e2e` - Run end-to-end tests
- `npm run storybook` - Start Storybook
- `npm run build-storybook` - Build Storybook

### Project Structure

```
src/
├── app/                    # Next.js 14 App Router
│   ├── layout.tsx         # Root layout with providers
│   ├── page.tsx           # Landing page
│   └── globals.css        # Global styles
├── components/            # Reusable React components
│   ├── ui/               # Base UI components
│   ├── layout/           # Layout components
│   ├── providers/        # Context providers
│   └── features/         # Feature-specific components
├── lib/                  # Utility functions
├── hooks/                # Custom React hooks
├── types/                # TypeScript type definitions
├── store/                # State management (Zustand)
├── api/                  # API client and data fetching
└── styles/               # Additional styles
```

### Key Technologies

- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first CSS framework
- **Radix UI** - Accessible UI primitives
- **TanStack Query** - Server state management
- **Zustand** - Client state management
- **Framer Motion** - Animations
- **Lucide React** - Icons

### Component Guidelines

#### Creating New Components

1. **Use TypeScript interfaces**
   ```typescript
   interface ButtonProps {
     variant?: 'primary' | 'secondary' | 'outline';
     size?: 'sm' | 'md' | 'lg';
     children: React.ReactNode;
     onClick?: () => void;
   }
   ```

2. **Use forwardRef for form components**
   ```typescript
   const Button = React.forwardRef<HTMLButtonElement, ButtonProps>(
     ({ variant = 'primary', size = 'md', children, ...props }, ref) => {
       return (
         <button ref={ref} className={cn(buttonVariants({ variant, size }))} {...props}>
           {children}
         </button>
       );
     }
   );
   ```

3. **Add display name**
   ```typescript
   Button.displayName = 'Button';
   ```

#### Styling Guidelines

- Use Tailwind CSS classes
- Create custom design tokens in `tailwind.config.js`
- Use CSS variables for theming
- Follow mobile-first responsive design
- Ensure accessibility with proper contrast ratios

### State Management

#### Server State (TanStack Query)
```typescript
// hooks/useCourses.ts
export const useCourses = () => {
  return useQuery({
    queryKey: ['courses'],
    queryFn: () => api.getCourses(),
    staleTime: 5 * 60 * 1000, // 5 minutes
  });
};
```

#### Client State (Zustand)
```typescript
// store/useAuthStore.ts
interface AuthStore {
  user: User | null;
  isAuthenticated: boolean;
  login: (credentials: LoginCredentials) => Promise<void>;
  logout: () => void;
}

export const useAuthStore = create<AuthStore>((set) => ({
  user: null,
  isAuthenticated: false,
  login: async (credentials) => {
    // Login logic
  },
  logout: () => {
    set({ user: null, isAuthenticated: false });
  },
}));
```

### API Integration

#### API Client Setup
```typescript
// api/client.ts
import axios from 'axios';

export const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
  timeout: 10000,
});

// Add request interceptor for auth
api.interceptors.request.use((config) => {
  const token = getToken();
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
```

#### Custom Hooks for API Calls
```typescript
// hooks/useApi.ts
export const useCreateCourse = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (data: CreateCourseData) => api.post('/courses', data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['courses'] });
    },
  });
};
```

### Testing

#### Unit Tests
```typescript
// __tests__/components/Button.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { Button } from '@/components/ui/Button';

describe('Button', () => {
  it('renders correctly', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByRole('button')).toBeInTheDocument();
  });

  it('handles click events', () => {
    const handleClick = jest.fn();
    render(<Button onClick={handleClick}>Click me</Button>);
    
    fireEvent.click(screen.getByRole('button'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });
});
```

#### E2E Tests
```typescript
// e2e/course-creation.spec.ts
import { test, expect } from '@playwright/test';

test('create course', async ({ page }) => {
  await page.goto('/courses/new');
  await page.fill('[data-testid="course-title"]', 'Test Course');
  await page.click('[data-testid="create-course-button"]');
  
  await expect(page).toHaveURL(/\/courses\/\d+/);
  await expect(page.locator('h1')).toContainText('Test Course');
});
```

### Accessibility

#### WCAG 2.1 AA Compliance

- Use semantic HTML elements
- Provide proper ARIA labels
- Ensure keyboard navigation
- Maintain color contrast ratios
- Add focus indicators

#### Example Accessible Component
```typescript
const AccessibleButton = ({ children, ...props }) => (
  <button
    {...props}
    aria-label={props['aria-label']}
    role={props.role}
    tabIndex={0}
    onKeyDown={(e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        props.onClick?.();
      }
    }}
  >
    {children}
  </button>
);
```

### Performance Optimization

#### Code Splitting
```typescript
// Lazy load components
const HeavyComponent = dynamic(() => import('./HeavyComponent'), {
  loading: () => <Skeleton />,
  ssr: false,
});
```

#### Image Optimization
```typescript
import Image from 'next/image';

<Image
  src="/hero-image.jpg"
  alt="Hero image"
  width={1200}
  height={600}
  priority
  placeholder="blur"
  blurDataURL="data:image/jpeg;base64,..."
/>
```

#### Bundle Analysis
```bash
npm run build
npm run analyze
```

### Environment Variables

#### Required Variables
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_URL=http://localhost:3000
NEXT_PUBLIC_WS_URL=ws://localhost:8000/ws
```

#### Optional Variables
```bash
NEXT_PUBLIC_SENTRY_DSN=
NEXT_PUBLIC_GOOGLE_ANALYTICS_ID=
NEXT_PUBLIC_ENABLE_AI_FEATURES=true
```

### Deployment

#### Vercel (Recommended)
1. Connect your GitHub repository to Vercel
2. Set environment variables in Vercel dashboard
3. Deploy automatically on push to main branch

#### Manual Deployment
```bash
npm run build
npm run start
```

### Troubleshooting

#### Common Issues

1. **TypeScript errors**
   ```bash
   npm run type-check
   ```

2. **Linting errors**
   ```bash
   npm run lint
   ```

3. **Build failures**
   ```bash
   npm run build
   ```

4. **Environment variables not loading**
   - Ensure `.env.local` exists
   - Restart development server
   - Check variable names start with `NEXT_PUBLIC_`

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Run linting and type checking
6. Submit a pull request

### Support

- **Documentation**: [docs.astralearn.ai](https://docs.astralearn.ai)
- **Issues**: [GitHub Issues](https://github.com/astralearn-ai/ai-powered-learning-management-system/issues)
- **Discussions**: [GitHub Discussions](https://github.com/astralearn-ai/ai-powered-learning-management-system/discussions)

---

Built with ❤️ by the AstraLearn AI Team
