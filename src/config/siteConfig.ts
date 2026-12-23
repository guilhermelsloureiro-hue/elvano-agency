/**
 * Configuração central da ELVANO Agency
 * Centraliza marca, links, número de WhatsApp e regras de mensagens
 */

export const siteConfig = {
  brandName: 'ELVANO Agency',
  brandTagline: 'Presença que valoriza. Estratégia que conecta.',
  concept: 'Estúdio digital premium em movimento',
  founder: 'Guilherme Lousada Loureiro',
  founderPhoto: '/guilherme_lousada.jpg',
  phoneDisplay: '(11) 91202-2007',
  phoneInternational: '5511912022007',
  phoneTelLink: 'tel:+5511912022007',
  whatsappBaseUrl: 'https://wa.me/5511912022007',
  instagramHandle: '@elvano.agency',
  instagramUrl: 'https://www.instagram.com/elvano.agency/',

  // Mensagem padrão institucional
  defaultWhatsAppMessage:
    'Olá, Guilherme! Conheci a ELVANO pelo site e gostaria de conversar sobre o meu negócio.',

  // Mensagem do botão principal: pedido de prévia gratuita
  previewWhatsAppMessage:
    'Olá, Guilherme! Vi o site da ELVANO e quero ver uma prévia do site do meu negócio. Meu negócio é: ',

  // Mensagem da chamada final
  finalCtaWhatsAppMessage:
    'Olá, Guilherme! Quero ver uma prévia do site do meu negócio. Meu negócio é: ',

  // Gerador robusto de links de WhatsApp com encoding correto
  getWhatsAppLink(customMessage?: string): string {
    const message = customMessage?.trim() || this.defaultWhatsAppMessage;
    return `${this.whatsappBaseUrl}?text=${encodeURIComponent(message)}`;
  },

  // Gerador de mensagem contextual para serviço específico sem preços públicos
  getServiceWhatsAppLink(serviceName: string): string {
    const text = `Olá, Guilherme! Vi o serviço "${serviceName}" no site da ELVANO e gostaria de entender o escopo e solicitar uma proposta personalizada para meu negócio.`;
    return this.getWhatsAppLink(text);
  },

  // Cores institucionais do novo conceito
  colors: {
    bgMain: '#141311',
    bgSecondary: '#201C18',
    surfaceCard: 'rgba(32, 28, 24, 0.72)',
    champagne: '#E3C8B2',
    champagneLight: '#F0D8C4',
    bronze: '#A88769',
    textPrimary: '#F5F3F0',
    textSecondary: '#C7BEB5',
  },

  // Navegação do site
  navLinks: [
    { label: 'Início', path: '/' },
    { label: 'Exemplos', path: '/exemplos' },
    { label: 'Serviços', path: '/servicos' },
    { label: 'Experiência', path: '/resultados' },
    { label: 'Sobre', path: '/sobre' },
    { label: 'Contato', path: '/contato' },
  ],
};
