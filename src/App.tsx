import React, { useState, useEffect, Suspense, lazy } from 'react';
import { AnimationProvider } from './context/AnimationContext';
import { AnimatedBackground } from './components/AnimatedBackground';
import { Header } from './components/Header';
import { Footer } from './components/Footer';
import { FloatingWhatsApp } from './components/FloatingWhatsApp';
import { ServiceDetailModal } from './components/ServiceDetailModal';
import { HomePage } from './pages/HomePage';
import { type ServiceItem } from './data/servicesData';

// Route-based code splitting for secondary pages to reduce initial bundle
const ExamplesPage = lazy(() => import('./pages/ExamplesPage').then((m) => ({ default: m.ExamplesPage })));
const ServicesPage = lazy(() => import('./pages/ServicesPage').then((m) => ({ default: m.ServicesPage })));
const ResultsPage = lazy(() => import('./pages/ResultsPage').then((m) => ({ default: m.ResultsPage })));
const AboutPage = lazy(() => import('./pages/AboutPage').then((m) => ({ default: m.AboutPage })));
const ContactPage = lazy(() => import('./pages/ContactPage').then((m) => ({ default: m.ContactPage })));
const PrivacyPage = lazy(() => import('./pages/PrivacyPage').then((m) => ({ default: m.PrivacyPage })));
const NotFoundPage = lazy(() => import('./pages/NotFoundPage').then((m) => ({ default: m.NotFoundPage })));

export default function App() {
  const [currentPath, setCurrentPath] = useState<string>(() => {
    return window.location.pathname || '/';
  });

  const [activeModalService, setActiveModalService] = useState<ServiceItem | null>(null);
  const [selectedContactServiceId, setSelectedContactServiceId] = useState<string | undefined>(undefined);

  // Sync browser URL with popstate (back/forward history)
  useEffect(() => {
    const handlePopState = () => {
      setCurrentPath(window.location.pathname || '/');
    };
    window.addEventListener('popstate', handlePopState);
    return () => window.removeEventListener('popstate', handlePopState);
  }, []);

  // Update document title dynamically per route
  useEffect(() => {
    const titles: Record<string, string> = {
      '/': 'ELVANO Agency | Sites para negócios de Cotia, Granja Viana, Embu das Artes e região',
      '/exemplos': 'Exemplos de sites por segmento | ELVANO Agency',
      '/servicos': 'Catálogo de Serviços | ELVANO Agency',
      '/resultados': 'Experiência | ELVANO Agency',
      '/sobre': 'Sobre a ELVANO | Guilherme Lousada Loureiro',
      '/contato': 'Contato Comercial | ELVANO Agency',
      '/privacidade': 'Privacidade & Dados | ELVANO Agency',
    };

    document.title = titles[currentPath] || 'ELVANO Agency';

    // Canonical por rota e noindex para páginas inexistentes
    const isKnownRoute = currentPath in titles;
    let canonical = document.querySelector<HTMLLinkElement>('link[rel="canonical"]');
    if (!canonical) {
      canonical = document.createElement('link');
      canonical.rel = 'canonical';
      document.head.appendChild(canonical);
    }
    canonical.href = `https://elvano-agency.com.br${isKnownRoute ? currentPath : '/'}`;

    let robots = document.querySelector<HTMLMetaElement>('meta[name="robots"]');
    if (!robots) {
      robots = document.createElement('meta');
      robots.name = 'robots';
      document.head.appendChild(robots);
    }
    robots.content = isKnownRoute ? 'index, follow' : 'noindex, follow';
  }, [currentPath]);

  const navigateTo = (path: string, options?: { serviceId?: string }) => {
    if (options?.serviceId) {
      setSelectedContactServiceId(options.serviceId);
    }
    window.history.pushState({}, '', path);
    setCurrentPath(path);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleOpenDetails = (service: ServiceItem) => {
    setActiveModalService(service);
  };

  const handleCloseDetails = () => {
    setActiveModalService(null);
  };

  const handleSelectServiceForContact = (serviceId: string) => {
    handleCloseDetails();
    navigateTo('/contato', { serviceId });
  };

  // Route resolver
  const renderCurrentPage = () => {
    switch (currentPath) {
      case '/':
        return (
          <HomePage
            onNavigate={navigateTo}
            onOpenDetails={handleOpenDetails}
          />
        );
      case '/exemplos':
        return <ExamplesPage />;
      case '/servicos':
        return <ServicesPage onOpenDetails={handleOpenDetails} />;
      case '/resultados':
        return <ResultsPage />;
      case '/sobre':
        return <AboutPage />;
      case '/contato':
        return <ContactPage initialServiceId={selectedContactServiceId} />;
      case '/privacidade':
        return <PrivacyPage />;
      default:
        return <NotFoundPage onNavigate={navigateTo} />;
    }
  };

  return (
    <AnimationProvider>
      <div className="relative min-h-screen bg-[#141311] text-[#F5F3F0] flex flex-col selection:bg-[#E3C8B2]/20 selection:text-[#F0D8C4]">
        {/* Global animated background on ALL routes */}
        <AnimatedBackground />

        {/* Global fixed top navigation */}
        <Header currentPath={currentPath} onNavigate={navigateTo} />

        {/* Main route content with lazy-route fallback */}
        <main className="flex-1 w-full" id="main-content">
          <Suspense
            fallback={
              <div className="min-h-[50vh] flex items-center justify-center" aria-label="Carregando conteúdo">
                <div className="w-8 h-8 rounded-full border-2 border-[#E3C8B2]/20 border-t-[#E3C8B2] animate-spin" />
              </div>
            }
          >
            {renderCurrentPage()}
          </Suspense>
        </main>

        {/* Global Footer */}
        <Footer onNavigate={navigateTo} />

        {/* Persistent Floating WhatsApp button */}
        <FloatingWhatsApp />

        {/* Accessible Service Detail Modal (Layer z-[100] above header & floating button) */}
        <ServiceDetailModal
          service={activeModalService}
          onClose={handleCloseDetails}
          onSelectForContact={handleSelectServiceForContact}
        />
      </div>
    </AnimationProvider>
  );
}
