import React from 'react';
import { servicesData, type ServiceItem } from '../data/servicesData';
import { ServiceCard } from '../components/ServiceCard';
import { Layers, AlertCircle, Sparkles } from 'lucide-react';
import { FinalCtaSection } from '../components/FinalCtaSection';

interface ServicesPageProps {
  onOpenDetails: (service: ServiceItem) => void;
}

export const ServicesPage: React.FC<ServicesPageProps> = ({ onOpenDetails }) => {
  return (
    <div className="relative z-10 pt-24 sm:pt-32 pb-16">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Page Title & Intro */}
        <div className="text-center max-w-3xl mx-auto mb-12">
          <div className="inline-flex items-center gap-2 text-xs font-semibold tracking-widest uppercase text-[#E3C8B2] mb-3">
            <Layers className="w-3.5 h-3.5" />
            <span>Serviços</span>
          </div>
          <h1 className="text-4xl sm:text-5xl font-serif text-[#F7F5F2] font-normal tracking-tight">
            O que a ELVANO faz pelo seu negócio
          </h1>
          <p className="mt-4 text-base sm:text-lg text-[#DDD4CB] leading-relaxed">
            Cinco serviços, cada um para um momento diferente do seu negócio. Tudo combinado por escrito antes de começar.
          </p>
        </div>

        {/* Commercial Disclaimers Block */}
        <div className="mb-10 max-w-4xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="p-4 rounded-xl bg-[#201C18]/85 border border-[#E3C8B2]/20 text-xs sm:text-sm text-[#DDD4CB] leading-relaxed flex items-start gap-3 shadow-md">
            <AlertCircle className="w-4 h-4 text-[#E3C8B2] shrink-0 mt-0.5" />
            <div>
              <strong className="text-[#F7F5F2] font-medium block mb-0.5">Como funcionam os anúncios:</strong>
              No marketplace, o trabalho é completo: vitrine, anúncios e gestão das campanhas. No Meta Ads e no Google Ads, a ELVANO cria as artes; a gestão das campanhas fica com você ou com quem já cuida delas.
            </div>
          </div>

          <div className="p-4 rounded-xl bg-[#201C18]/85 border border-[#E3C8B2]/20 text-xs sm:text-sm text-[#DDD4CB] leading-relaxed flex items-start gap-3 shadow-md">
            <Sparkles className="w-4 h-4 text-[#E3C8B2] shrink-0 mt-0.5" />
            <div>
              <strong className="text-[#F7F5F2] font-medium block mb-0.5">Escopo por Projeto:</strong>
              Serviços de design e desenvolvimento são estruturados sob medida. Entregas, prazos, revisões e condições comerciais são formalizados por escrito antes do início.
            </div>
          </div>
        </div>

        {/* Services Grid (3 columns on desktop, 2 on tablet, 1 on mobile) */}
        <div className="flex flex-wrap justify-center gap-6 sm:gap-8">
          {servicesData.map((service) => (
            <div key={service.id} className="flex w-full md:w-[calc(50%-1rem)] lg:w-[calc(33.333%-1.34rem)]">
            <ServiceCard
              key={service.id}
              service={service}
              onOpenDetails={onOpenDetails}
            />
            </div>
          ))}
        </div>
      </div>

      {/* Final CTA */}
      <FinalCtaSection />
    </div>
  );
};
