import designInstagramWebp from '../assets/images/design_instagram_custom_1791984971502.webp';
import siteCompletoWebp from '../assets/images/site_completo_custom_1791984977344.webp';
import reformulacaoWebp from '../assets/images/reformulacao_service_1793015377831.webp';
import manutencaoWebp from '../assets/images/manutencao_service_1793015392722.webp';
import marketplacePerfWebp from '../assets/images/marketplace_perf_custom_1791984972341.webp';

import designInstagramJpg from '../assets/images/design_instagram_custom_1791984971502.jpg';
import siteCompletoJpg from '../assets/images/site_completo_custom_1791984977344.jpg';
import reformulacaoJpg from '../assets/images/reformulacao_service_1793015377831.jpg';
import manutencaoJpg from '../assets/images/manutencao_service_1793015392722.jpg';
import marketplacePerfJpg from '../assets/images/marketplace_perf_custom_1791984972341.jpg';

export type ServiceCategory = 'todos' | 'anuncios' | 'marketplace' | 'design' | 'sites' | 'integradas';

export interface ServiceItem {
  id: string;
  name: string;
  shortName?: string;
  slug: string;
  categories: ServiceCategory[];
  billingType: 'mensal' | 'projeto';
  badge?: string;
  description: string;
  deliveries: [string, string, string];
  baseScope: string;
  scopeConditions: string;
  idealFor: string;
  imageSrc: string;
  imageFallback: string;
  mockupType:
    | 'meta'
    | 'google'
    | 'meta-google'
    | 'marketplace'
    | 'gestao'
    | 'instagram'
    | 'loja'
    | 'site'
    | 'landing-page'
    | 'reformulacao'
    | 'manutencao'
    | 'criativos';
}

export const serviceCategories: { id: ServiceCategory; label: string }[] = [
  { id: 'todos', label: 'Todos' },
  { id: 'sites', label: 'Sites' },
  { id: 'marketplace', label: 'Marketplace' },
  { id: 'design', label: 'Design' },
];

export const servicesData: ServiceItem[] = [
  {
    id: 'site-completo',
    name: 'Site Novo',
    slug: 'site-completo',
    categories: ['sites'],
    billingType: 'projeto',
    badge: 'Sem site ainda',
    description:
      'Um site profissional para o seu negócio aparecer no Google e receber clientes pelo WhatsApp. Pode ser uma página única ou um site com várias páginas.',
    deliveries: [
      'Design exclusivo com as cores, fotos e informações do seu negócio',
      'Funciona bem no celular, carrega rápido e tem botão de WhatsApp em todas as páginas',
      'Página única (landing page) ou site completo, conforme o que o seu negócio precisa',
    ],
    baseScope:
      'Planejamento das páginas, design, desenvolvimento responsivo para celular e computador, configuração básica para o Google e contato direto pelo WhatsApp. Antes de contratar, você vê uma prévia da página inicial.',
    scopeConditions:
      'Número de páginas, textos, prazos, revisões e período de suporte inicial constam na proposta. Domínio e hospedagem são contratados pelo cliente.',
    idealFor:
      'Negócios locais, profissionais e empresas que ainda dependem só do Instagram ou do boca a boca e querem ser encontrados no Google.',
    imageSrc: siteCompletoWebp,
    imageFallback: siteCompletoJpg,
    mockupType: 'site',
  },
  {
    id: 'reformulacao-sites',
    name: 'Reformulação de Site',
    slug: 'reformulacao-sites',
    categories: ['sites'],
    billingType: 'projeto',
    badge: 'Já tem site',
    description:
      'Seu site já existe, mas está lento, desatualizado ou ruim no celular? Ele ganha visual novo, velocidade e mais contatos.',
    deliveries: [
      'Análise do site atual: velocidade, celular e o que faz o visitante desistir',
      'Visual renovado, mantendo o que já funciona e o endereço do site',
      'Otimização de imagens e código para carregar rápido',
    ],
    baseScope:
      'Diagnóstico do site atual, redesenho das páginas combinadas na proposta e otimização técnica de velocidade e uso no celular.',
    scopeConditions:
      'O escopo é definido depois da análise do site existente. Migrações de sistemas complexos ou lojas com muitos plugins são combinadas à parte na proposta.',
    idealFor:
      'Empresas que já têm site, mas sentem que ele não passa confiança, demora para abrir ou não traz contatos.',
    imageSrc: reformulacaoWebp,
    imageFallback: reformulacaoJpg,
    mockupType: 'reformulacao',
  },
  {
    id: 'manutencao-suporte',
    name: 'Manutenção Mensal',
    slug: 'manutencao-suporte',
    categories: ['sites'],
    billingType: 'mensal',
    badge: 'Mensal',
    description:
      'Alguém cuidando do seu site todo mês: atualizações, correções e mudanças de textos, fotos e promoções quando você precisar.',
    deliveries: [
      'Verificação periódica para o site continuar no ar e funcionando',
      'Atualização de textos, fotos, preços e promoções',
      'Atendimento direto pelo WhatsApp para correções',
    ],
    baseScope:
      'Suporte contínuo para manter o site seguro, rápido e atualizado, com ajustes de conteúdo conforme o pacote combinado em proposta.',
    scopeConditions:
      'Cobre ajustes na estrutura existente. Páginas novas, redesenho ou sistemas novos são orçados como projeto à parte.',
    idealFor:
      'Quem não tem tempo nem equipe para cuidar do site e quer ele sempre atualizado.',
    imageSrc: manutencaoWebp,
    imageFallback: manutencaoJpg,
    mockupType: 'manutencao',
  },
  {
    id: 'marketplace-performance',
    name: 'Loja no Marketplace',
    slug: 'marketplace-performance',
    categories: ['marketplace'],
    billingType: 'mensal',
    badge: 'Mercado Livre',
    description:
      'Trabalho completo no Mercado Livre, na Shopee e em outros marketplaces: vitrine profissional, anúncios e gestão das campanhas patrocinadas.',
    deliveries: [
      'Padrão visual da loja: banners, vitrine, fotos e capas dos anúncios',
      'Gestão dos anúncios patrocinados dentro do marketplace',
      'Acompanhamento mensal dos resultados com recomendações práticas',
    ],
    baseScope:
      'Organização visual da loja e dos anúncios, planejamento e acompanhamento da mídia patrocinada em 1 marketplace, com leitura dos indicadores e ajustes.',
    scopeConditions:
      'A verba dos anúncios é paga pelo cliente direto ao marketplace. Estoque, envio, atendimento ao comprador e operação completa da conta não estão inclusos.',
    idealFor:
      'Lojistas que já vendem em marketplaces e querem uma vitrine mais profissional e mais vendas.',
    imageSrc: marketplacePerfWebp,
    imageFallback: marketplacePerfJpg,
    mockupType: 'marketplace',
  },
  {
    id: 'design-instagram',
    name: 'Design para Instagram e Anúncios',
    shortName: 'Design e Instagram',
    slug: 'design-instagram',
    categories: ['design'],
    billingType: 'projeto',
    badge: 'Sua marca',
    description:
      'Um Instagram com cara profissional e artes prontas para posts, stories e anúncios, todas no padrão da sua marca.',
    deliveries: [
      'Direção visual do perfil: cores, fontes e organização do feed',
      'Modelos editáveis de posts e stories',
      'Artes nos formatos certos para anúncios no Meta Ads e no Google Ads',
    ],
    baseScope:
      'Briefing do negócio, definição do visual, organização do feed e criação dos modelos e peças combinados em proposta.',
    scopeConditions:
      'Quantidade de peças, formatos, prazos e revisões constam na proposta. Para Meta Ads e Google Ads, a entrega são as artes: a gestão das campanhas não está inclusa. Não inclui gestão diária do perfil.',
    idealFor:
      'Negócios que querem passar mais confiança para quem chega ao perfil e ter artes prontas para divulgar.',
    imageSrc: designInstagramWebp,
    imageFallback: designInstagramJpg,
    mockupType: 'instagram',
  },
];
