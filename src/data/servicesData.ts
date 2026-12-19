import designInstagramWebp from '../assets/images/design_instagram_custom_1791984971502.webp';
import designLojaWebp from '../assets/images/design_loja_custom_1791984974722.webp';
import siteCompletoWebp from '../assets/images/site_completo_custom_1791984977344.webp';
import landingPageWebp from '../assets/images/landing_page_service_1793015364654.webp';
import reformulacaoWebp from '../assets/images/reformulacao_service_1793015377831.webp';
import manutencaoWebp from '../assets/images/manutencao_service_1793015392722.webp';
import marketplacePerfWebp from '../assets/images/marketplace_perf_custom_1791984972341.webp';
import criativosWebp from '../assets/images/criativos_service_1793015410131.webp';

import designInstagramJpg from '../assets/images/design_instagram_custom_1791984971502.jpg';
import designLojaJpg from '../assets/images/design_loja_custom_1791984974722.jpg';
import siteCompletoJpg from '../assets/images/site_completo_custom_1791984977344.jpg';
import landingPageJpg from '../assets/images/landing_page_service_1793015364654.jpg';
import reformulacaoJpg from '../assets/images/reformulacao_service_1793015377831.jpg';
import manutencaoJpg from '../assets/images/manutencao_service_1793015392722.jpg';
import marketplacePerfJpg from '../assets/images/marketplace_perf_custom_1791984972341.jpg';
import criativosJpg from '../assets/images/criativos_service_1793015410131.jpg';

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
    name: 'Site Completo e Funcional',
    slug: 'site-completo',
    categories: ['sites'],
    billingType: 'projeto',
    description: 'Um site profissional para apresentar seu negócio e facilitar o contato com seus clientes.',
    deliveries: [
      'Planejamento de arquitetura de informação e design exclusivo',
      'Desenvolvimento com código moderno, responsivo e de rápido carregamento',
      'Navegação estruturada com integração direta de WhatsApp comercial',
    ],
    baseScope:
      'Planejamento da estrutura de páginas, design de interface, desenvolvimento web responsivo para celular, tablet e computador, rotas combinadas e canal de contato direto por WhatsApp.',
    scopeConditions:
      'Número de páginas, produção de textos especializados, prazos, revisões e período de suporte inicial são especificados na proposta. Custos de registro de domínio anual e assinatura de hospedagem são contratados pelo cliente.',
    idealFor:
      'Empresas, consultorias e profissionais liberais que precisam de uma presença digital sólida, confiável e pensada para converter visitantes em conversas reais.',
    imageSrc: siteCompletoWebp,
    imageFallback: siteCompletoJpg,
    mockupType: 'site',
  },
  {
    id: 'landing-page',
    name: 'Criação de Landing Pages',
    slug: 'landing-page',
    categories: ['sites'],
    billingType: 'projeto',
    badge: 'Alta conversão',
    description:
      'Desenvolvimento de páginas direcionadas à apresentação de ofertas, captura de contatos e campanhas digitais.',
    deliveries: [
      'Estrutura com foco direto em conversão, hierarquia visual e chamada para ação (CTA)',
      'Desenvolvimento com carregamento veloz, totalmente responsivo para celulares e desktops',
      'Integração direta com WhatsApp, formulário de contato e pronta para receber anúncios',
    ],
    baseScope:
      'Planejamento da arquitetura da página única (one-page), estruturação do copywriting dos blocos da oferta, design de interface personalizado no padrão visual da marca e codificação web de alto desempenho com botões de conversão integrados.',
    scopeConditions:
      'Desenvolvimento de página única (one-page). Quantidade de seções, integrações adicionais de CRM, rodadas de revisão e prazos constam na proposta comercial. Registro de domínio e provedor de hospedagem são contratados pelo cliente.',
    idealFor:
      'Negócios que querem divulgar uma oferta, um serviço ou uma promoção e precisam de uma página específica, rápida e atraente para transformar cliques em contatos ou pedidos.',
    imageSrc: landingPageWebp,
    imageFallback: landingPageJpg,
    mockupType: 'landing-page',
  },
  {
    id: 'reformulacao-sites',
    name: 'Reformulação e Otimização de Sites',
    slug: 'reformulacao-sites',
    categories: ['sites'],
    billingType: 'projeto',
    badge: 'Modernização & Velocidade',
    description:
      'Modernização de sites existentes, melhorias de usabilidade, responsividade, desempenho e organização visual.',
    deliveries: [
      'Auditoria de usabilidade, velocidade de carregamento e navegabilidade mobile',
      'Redesenho da interface visual com estética premium, elegante e contemporânea',
      'Otimização técnica de código, imagens e redução de tempos de resposta',
    ],
    baseScope:
      'Diagnóstico completo da estrutura atual, redesenho das páginas e seções acordadas em proposta, refatoração de código com foco em Core Web Vitals e eliminação de gargalos que prejudicam a navegação no celular.',
    scopeConditions:
      'Escopo detalhado a partir da análise da plataforma e do código do site existente. Migrações complexas de banco de dados legado, lojas com centenas de plugins ou sistemas customizados de terceiros serão especificadas e alinhadas na proposta.',
    idealFor:
      'Empresas que já contam com um site publicado, mas percebem que ele está lento, confuso no celular, com visual ultrapassado ou com baixa taxa de conversão.',
    imageSrc: reformulacaoWebp,
    imageFallback: reformulacaoJpg,
    mockupType: 'reformulacao',
  },
  {
    id: 'manutencao-suporte',
    name: 'Manutenção e Suporte Digital',
    slug: 'manutencao-suporte',
    categories: ['sites'],
    billingType: 'mensal',
    badge: 'Estabilidade técnica',
    description:
      'Atualizações, correções e suporte técnico contínuo conforme as entregas definidas em proposta.',
    deliveries: [
      'Acompanhamento preventivo de integridade, links quebrados e funcionamento',
      'Pequenas atualizações periódicas de textos, imagens, banners e ofertas',
      'Canal direto e prioritário via WhatsApp para correções técnicas pontuais',
    ],
    baseScope:
      'Suporte técnico contínuo para manter seu site seguro, veloz e atualizado. Atendimento para ajustes de conteúdo e revisões periódicas conforme o pacote de horas ou demandas acordado em proposta.',
    scopeConditions:
      'O suporte cobre manutenção e ajustes na estrutura já existente. Não inclui desenvolvimento de novas páginas completas, redesenho estrutural ou criação de novos sistemas, que são cotados separadamente como novos projetos.',
    idealFor:
      'Empresas que não dispõem de equipe interna de desenvolvimento e necessitam da tranquilidade de ter um profissional cuidando da estabilidade e atualização do seu site.',
    imageSrc: manutencaoWebp,
    imageFallback: manutencaoJpg,
    mockupType: 'manutencao',
  },
  {
    id: 'marketplace-performance',
    name: 'Marketplace Performance',
    slug: 'marketplace-performance',
    categories: ['marketplace'],
    billingType: 'mensal',
    badge: 'Anúncios no marketplace',
    description: 'Gestão de anúncios patrocinados e análise de oportunidades para seus produtos no marketplace.',
    deliveries: [
      'Planejamento de mídia patrocinada em 1 marketplace de atuação',
      'Acompanhamento de campanhas, lances e indicadores de conversão',
      'Análise de curva de produtos com recomendações práticas de otimização',
    ],
    baseScope:
      'Planejamento de mídia patrocinada na plataforma de marketplace escolhida, acompanhamento das campanhas ativas, leitura analítica de indicadores e recomendações táticas.',
    scopeConditions:
      'Gestão focada em mídia de desempenho no canal. Controle de estoque físico, empacotamento, logística de envio, atendimento ao comprador (SAC) e operação integral da conta não estão inclusos. A verba dos anúncios é paga pelo cliente diretamente ao marketplace.',
    idealFor:
      'Lojistas que já vendem em marketplaces e querem acelerar o giro dos produtos através de tráfego patrocinado inteligente.',
    imageSrc: marketplacePerfWebp,
    imageFallback: marketplacePerfJpg,
    mockupType: 'marketplace',
  },
  {
    id: 'design-loja-virtual',
    name: 'Design de Loja Virtual e Marketplace',
    shortName: 'Design de Loja e Marketplace',
    slug: 'design-loja-virtual',
    categories: ['design', 'marketplace'],
    billingType: 'projeto',
    description: 'Uma vitrine mais organizada e profissional na sua loja virtual ou na sua loja no marketplace.',
    deliveries: [
      'Direção visual personalizada e coerente com o público-alvo',
      'Banners, vitrine e página inicial da loja virtual ou da loja no marketplace',
      'Padronização visual das fotos e capas dos anúncios de produtos',
    ],
    baseScope:
      'Direção visual da loja, criação de banners principais e secundários, organização da vitrine e padrão visual para as fotos e capas dos anúncios, conforme a plataforma utilizada (loja virtual própria ou marketplace como Mercado Livre e Shopee).',
    scopeConditions:
      'Serviço focado na criação e design visual. Custos da plataforma, cadastramento em massa de centenas de produtos, configuração de meios de pagamento, integrações de ERP e programação avançada são alinhados em proposta à parte caso necessários.',
    idealFor:
      'Lojas que vendem pela internet, no próprio site ou em marketplaces, e sentem que a vitrine atual não transmite o valor dos seus produtos.',
    imageSrc: designLojaWebp,
    imageFallback: designLojaJpg,
    mockupType: 'loja',
  },
  {
    id: 'design-instagram',
    name: 'Design para Instagram',
    slug: 'design-instagram',
    categories: ['design'],
    billingType: 'projeto',
    description: 'Uma apresentação visual coerente para sua marca no Instagram.',
    deliveries: [
      'Briefing com diagnóstico estético e definição de direção visual',
      'Organização harmoniosa da grade de perfil e paleta tipográfica',
      'Modelos de peças estratégicas editáveis combinados em proposta',
    ],
    baseScope:
      'Briefing do negócio, estudo de referências visuais, organização estética da grade do perfil e desenvolvimento de modelos de peças essenciais definidos em proposta.',
    scopeConditions:
      'Serviço contratado por projeto (escopo fechado). Quantidade exata de peças, formatos, prazos de entrega e rodadas de revisão constam expressamente na proposta comercial. Não se trata de gestão diária de mídias sociais nem produção de stories em tempo real.',
    idealFor:
      'Profissionais e marcas que desejam profissionalizar seu feed, transmitindo autoridade imediata a quem chega ao perfil.',
    imageSrc: designInstagramWebp,
    imageFallback: designInstagramJpg,
    mockupType: 'instagram',
  },
  {
    id: 'criativos-campanhas',
    name: 'Criativos para Campanhas',
    slug: 'criativos-campanhas',
    categories: ['design'],
    billingType: 'projeto',
    badge: 'Foco em cliques',
    description:
      'Elaboração de peças gráficas, banners e materiais publicitários digitais pensados para atrair a atenção do seu público.',
    deliveries: [
      'Peças visuais nos formatos técnicos ideais para feed, stories e rede de display',
      'Design alinhado com a paleta de cores, tipografia e identidade da sua marca',
      'Variações de títulos e abordagens visuais para testes práticos de engajamento',
    ],
    baseScope:
      'Planejamento visual das peças para anúncios digitais, criação estética em alta resolução, testes de legibilidade e entrega nos formatos otimizados para veiculação no Meta Ads, Google ou marketplaces.',
    scopeConditions:
      'Serviço focado exclusivamente na produção das artes gráficas digitais. A quantidade de formatos, peças, rodadas de revisão e prazos constam na proposta. A gestão de veiculação e a verba de anúncios não estão inclusas.',
    idealFor:
      'Negócios que já investem ou planejam investir em anúncios e precisam de criativos com acabamento visual superior para destacar suas ofertas e aumentar as taxas de cliques.',
    imageSrc: criativosWebp,
    imageFallback: criativosJpg,
    mockupType: 'criativos',
  },
];
