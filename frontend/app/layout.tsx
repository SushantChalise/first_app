import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'Nepal Intelligence Platform',
  description: 'Nepal\'s first comprehensive intelligence platform',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className={inter.className}>
        <nav className="bg-nepal-blue text-white p-4">
          <div className="container mx-auto flex justify-between items-center">
            <h1 className="text-2xl font-bold">Nepal Intelligence</h1>
            <div className="space-x-4">
              <a href="/" className="hover:underline">Home</a>
              <a href="/news" className="hover:underline">News</a>
              <a href="/predictions" className="hover:underline">Predictions</a>
              <a href="/polls" className="hover:underline">Polls</a>
              <a href="/login" className="hover:underline">Login</a>
            </div>
          </div>
        </nav>
        <main className="container mx-auto py-8">
          {children}
        </main>
        <footer className="bg-gray-800 text-white p-8 mt-12">
          <div className="container mx-auto text-center">
            <p>&copy; 2024 Nepal Intelligence Platform. All rights reserved.</p>
          </div>
        </footer>
      </body>
    </html>
  )
}
