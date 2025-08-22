import * as React from 'react';
import { cva, type VariantProps } from 'class-variance-authority';
import { cn } from '@/lib/utils';

// Badge variant definitions
const badgeVariants = cva(
  'inline-flex items-center rounded-full border px-2.5 py-0.5 text-xs font-semibold transition-colors focus:outline-none focus:ring-2 focus:ring-ring focus:ring-offset-2',
  {
    variants: {
      variant: {
        // Default badge
        default: 'border-transparent bg-primary text-primary-foreground hover:bg-primary/80',
        // Secondary badge
        secondary: 'border-transparent bg-secondary text-secondary-foreground hover:bg-secondary/80',
        // Destructive badge
        destructive: 'border-transparent bg-destructive text-destructive-foreground hover:bg-destructive/80',
        // Outline badge
        outline: 'text-foreground',
        // Success badge
        success: 'border-transparent bg-success text-success-foreground hover:bg-success/80',
        // Warning badge
        warning: 'border-transparent bg-warning text-warning-foreground hover:bg-warning/80',
        // Info badge
        info: 'border-transparent bg-blue-500 text-white hover:bg-blue-600',
        // Light badge
        light: 'border-transparent bg-gray-100 text-gray-800 hover:bg-gray-200 dark:bg-gray-800 dark:text-gray-200 dark:hover:bg-gray-700',
      },
    },
    defaultVariants: {
      variant: 'default',
    },
  }
);

// Badge component interface
export interface BadgeProps
  extends React.HTMLAttributes<HTMLDivElement>,
    VariantProps<typeof badgeVariants> {
  // Optional icon to display
  icon?: React.ReactNode;
  // Whether to show a dot indicator
  dot?: boolean;
  // Dot color (when dot is true)
  dotColor?: string;
}

// Main Badge component
const Badge = React.forwardRef<HTMLDivElement, BadgeProps>(
  ({ className, variant, icon, dot, dotColor, children, ...props }, ref) => {
    return (
      <div
        ref={ref}
        className={cn(badgeVariants({ variant }), className)}
        {...props}
      >
        {/* Dot indicator */}
        {dot && (
          <div
            className={cn(
              'mr-1.5 h-1.5 w-1.5 rounded-full',
              dotColor || 'bg-current'
            )}
          />
        )}
        
        {/* Icon */}
        {icon && <span className="mr-1.5 flex-shrink-0">{icon}</span>}
        
        {/* Badge content */}
        {children}
      </div>
    );
  }
);

// Display name for React DevTools
Badge.displayName = 'Badge';

export { Badge, badgeVariants };
