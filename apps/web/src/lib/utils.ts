import { type ClassValue, clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
    return twMerge(clsx(inputs));
}

export function formatCurrency(amount: number, currency = 'USD'): string {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency,
    }).format(amount);
}

export function formatNumber(num: number, decimals = 0): string {
    return new Intl.NumberFormat('en-US', {
        minimumFractionDigits: decimals,
        maximumFractionDigits: decimals,
    }).format(num);
}

export function formatPercentage(value: number, decimals = 1): string {
    return `${formatNumber(value, decimals)}%`;
}

export function formatDate(date: Date | string): string {
    const d = typeof date === 'string' ? new Date(date) : date;
    return new Intl.DateTimeFormat('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
    }).format(d);
}

export function formatDateTime(date: Date | string): string {
    const d = typeof date === 'string' ? new Date(date) : date;
    return new Intl.DateTimeFormat('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
    }).format(d);
}

export function truncateText(text: string, maxLength: number): string {
    if (text.length <= maxLength) return text;
    return text.slice(0, maxLength) + '...';
}

export function debounce<T extends (...args: any[]) => any>(
    func: T,
    wait: number
): (...args: Parameters<T>) => void {
    let timeout: NodeJS.Timeout;
    return (...args: Parameters<T>) => {
        clearTimeout(timeout);
        timeout = setTimeout(() => func(...args), wait);
    };
}

export function throttle<T extends (...args: any[]) => any>(
    func: T,
    limit: number
): (...args: Parameters<T>) => void {
    let inThrottle: boolean;
    return (...args: Parameters<T>) => {
        if (!inThrottle) {
            func(...args);
            inThrottle = true;
            setTimeout(() => (inThrottle = false), limit);
        }
    };
}

export function generateId(): string {
    return Math.random().toString(36).substr(2, 9);
}

export function isValidEmail(email: string): boolean {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

export function isValidPhone(phone: string): boolean {
    const phoneRegex = /^\+?[\d\s\-\(\)]{10,}$/;
    return phoneRegex.test(phone);
}

export function isValidZipCode(zipCode: string): boolean {
    const zipRegex = /^\d{5}(-\d{4})?$/;
    return zipRegex.test(zipCode);
}

export function calculateDistance(
    lat1: number,
    lon1: number,
    lat2: number,
    lon2: number
): number {
    const R = 3959; // Earth's radius in miles
    const dLat = (lat2 - lat1) * (Math.PI / 180);
    const dLon = (lon2 - lon1) * (Math.PI / 180);
    const a =
        Math.sin(dLat / 2) * Math.sin(dLat / 2) +
        Math.cos(lat1 * (Math.PI / 180)) *
        Math.cos(lat2 * (Math.PI / 180)) *
        Math.sin(dLon / 2) *
        Math.sin(dLon / 2);
    const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
    return R * c;
}

export function calculateCapRate(
    netOperatingIncome: number,
    purchasePrice: number
): number {
    if (purchasePrice === 0) return 0;
    return (netOperatingIncome / purchasePrice) * 100;
}

export function calculateCashOnCashReturn(
    annualCashFlow: number,
    totalInvestment: number
): number {
    if (totalInvestment === 0) return 0;
    return (annualCashFlow / totalInvestment) * 100;
}

export function calculateDSCR(
    netOperatingIncome: number,
    annualDebtService: number
): number {
    if (annualDebtService === 0) return 0;
    return netOperatingIncome / annualDebtService;
}

export function calculateGrossRentMultiplier(
    purchasePrice: number,
    annualGrossRent: number
): number {
    if (annualGrossRent === 0) return 0;
    return purchasePrice / annualGrossRent;
}

export function getInvestmentGrade(score: number): string {
    if (score >= 80) return 'A';
    if (score >= 60) return 'B';
    if (score >= 40) return 'C';
    return 'D';
}

export function getInvestmentGradeColor(grade: string): string {
    switch (grade) {
        case 'A':
            return 'text-green-600 bg-green-100';
        case 'B':
            return 'text-blue-600 bg-blue-100';
        case 'C':
            return 'text-yellow-600 bg-yellow-100';
        case 'D':
            return 'text-red-600 bg-red-100';
        default:
            return 'text-gray-600 bg-gray-100';
    }
}

export function getPropertyTypeLabel(type: string): string {
    const labels: Record<string, string> = {
        single_family: 'Single Family',
        multi_family: 'Multi Family',
        condo: 'Condo',
        townhouse: 'Townhouse',
        commercial: 'Commercial',
        industrial: 'Industrial',
        land: 'Land',
        mixed_use: 'Mixed Use',
        other: 'Other',
    };
    return labels[type] || type;
}

export function getPropertyStatusLabel(status: string): string {
    const labels: Record<string, string> = {
        active: 'Active',
        pending: 'Pending',
        sold: 'Sold',
        rented: 'Rented',
        off_market: 'Off Market',
        expired: 'Expired',
        withdrawn: 'Withdrawn',
    };
    return labels[status] || status;
}

export function getPropertyStatusColor(status: string): string {
    switch (status) {
        case 'active':
            return 'text-green-600 bg-green-100';
        case 'pending':
            return 'text-yellow-600 bg-yellow-100';
        case 'sold':
            return 'text-blue-600 bg-blue-100';
        case 'rented':
            return 'text-purple-600 bg-purple-100';
        case 'off_market':
            return 'text-gray-600 bg-gray-100';
        case 'expired':
            return 'text-red-600 bg-red-100';
        case 'withdrawn':
            return 'text-orange-600 bg-orange-100';
        default:
            return 'text-gray-600 bg-gray-100';
    }
}
