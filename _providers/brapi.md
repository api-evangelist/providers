---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 68.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ASL Tecnologia LTDA Agentic Access
  operation_count: 102
  slug: brapi-agentic-access
  summary_line: 102 operations
api_count: 2
apis:
- description: Access structured financial statement data for Brazilian listed companies including balance sheets (BP), income statements (DRE), cash flow (DFC), and value added statements (DVA). Historical data ava
  name: brapi Fundamentals API
  slug: fundamentals-api
- description: Retrieve complete dividend and earnings distribution history for B3-listed securities, enabling portfolio yield analysis and income tracking.
  name: brapi Dividends API
  slug: dividends-api
- description: Access cryptocurrency prices denominated in Brazilian Reals (BRL), supporting investment analysis and portfolio management for Brazilian digital asset investors.
  name: brapi Cryptocurrency API
  slug: crypto-api
- description: Retrieve Brazilian Real (BRL) exchange rates against major global currencies, sourced from Banco Central do Brasil data.
  name: brapi Exchange Rates API
  slug: exchange-api
- description: Access Brazilian macroeconomic indicators including IPCA (consumer price index), IGPM (market general price index), INPC, and SELIC interest rate data published by Banco Central do Brasil.
  name: brapi Economic Indicators API
  slug: indicators-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Criptomoedas API from brapi — 2 operation(s) for criptomoedas.
  name: brapi Criptomoedas API
  slug: brapi-criptomoedas-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Fiis API from brapi — 6 operation(s) for fiis.
  name: brapi Fiis API
  slug: brapi-fiis-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Inflacao API from brapi — 2 operation(s) for inflacao.
  name: brapi Inflacao API
  slug: brapi-inflacao-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Moedas API from brapi — 2 operation(s) for moedas.
  name: brapi Moedas API
  slug: brapi-moedas-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Opcoes API from brapi — 4 operation(s) for opcoes.
  name: brapi Opcoes API
  slug: brapi-opcoes-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Quote API from brapi — 2 operation(s) for quote.
  name: brapi Quote API
  slug: brapi-quote-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Taxa Basica De Juros API from brapi — 2 operation(s) for taxa basica de juros.
  name: brapi Taxa Basica De Juros API
  slug: brapi-taxa-basica-de-juros-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: Dados da conta autenticada, como plano atual e uso da janela vigente.
  name: brapi Conta API
  slug: brapi-conta-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: Descubra e consulte fundos brasileiros listados e estruturados, incluindo FIIs, FIAGROs, FI-Infra/FIFs, FIDCs e FIPs.
  name: brapi Fundos API
  slug: brapi-fundos-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Futuros API from brapi — 5 operation(s) for futuros.
  name: brapi Futuros API
  slug: brapi-futuros-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: The Indicadores API from brapi — 4 operation(s) for indicadores.
  name: brapi Indicadores API
  slug: brapi-indicadores-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: Acompanhe os principais indicadores macroeconômicos do Brasil, incluindo inflação (IPCA, IGP-M), Taxa Selic, agregados monetários e atividade.
  name: brapi Macroeconomia API
  slug: brapi-macroeconomia-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: Consulte dados de títulos públicos e outros instrumentos de renda fixa brasileira.
  name: brapi Renda Fixa API
  slug: brapi-renda-fixa-api
- baseURL: https://brapi.dev
  baseurl_source: spec
  description: Descubra, filtre e valide tickers B3 disponíveis na brapi. Use como camada de identidade antes dos endpoints de dados de mercado.
  name: brapi Tickers API
  slug: brapi-tickers-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: The Ações API from ASL Tecnologia LTDA, for ações.
  name: ASL Tecnologia LTDA Ações API
  slug: brapi-acoes-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: The Arquivos completos API from ASL Tecnologia LTDA, for arquivos completos.
  name: ASL Tecnologia LTDA Arquivos completos API
  slug: brapi-arquivos-completos-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: Monitore taxas de câmbio entre moedas fiduciárias de todo o mundo, com atualizações frequentes e dados históricos.
  name: ASL Tecnologia LTDA Câmbio API
  slug: brapi-cambio-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: Consulte informações detalhadas sobre ações, BDRs, ETFs e índices brasileiros. Obtenha preços em tempo real, dados fundamentalistas, históricos e dividendos.
  name: ASL Tecnologia LTDA Cotações API
  slug: brapi-cotacoes-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: 'Acesse dados completos de FIIs: cotações, indicadores fundamentalistas (P/VP, DY), relatórios gerenciais e histórico de proventos.'
  name: ASL Tecnologia LTDA Fundos Imobiliários API
  slug: brapi-fundos-imobiliarios-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: Notícias de empresas da B3 e do mercado, com resumo, sentimento, importância e ativos citados.
  name: ASL Tecnologia LTDA Notícias API
  slug: brapi-noticias-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: The Opções sobre Futuros API from ASL Tecnologia LTDA, for opções sobre futuros.
  name: ASL Tecnologia LTDA Opções sobre Futuros API
  slug: brapi-opcoes-sobre-futuros-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: Ferramentas auxiliares para descobrir ativos disponíveis e verificar a saúde da API.
  name: ASL Tecnologia LTDA Utilitários API
  slug: brapi-utilitarios-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  conformant_ops: 11
  description: The Ações API from ASL Tecnologia LTDA, for ações.
  name: ASL Tecnologia LTDA Ações API
  slug: brapi-a-es-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: Monitore taxas de câmbio entre moedas fiduciárias de todo o mundo, com atualizações frequentes e dados históricos.
  name: ASL Tecnologia LTDA Câmbio API
  slug: brapi-c-mbio-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Consulte informações detalhadas sobre ações, BDRs, ETFs e índices brasileiros. Obtenha preços em tempo real, dados fundamentalistas, históricos e dividendos.
  name: ASL Tecnologia LTDA Cotações API
  slug: brapi-cota-es-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  conformant_ops: 1
  description: 'Acesse dados completos de FIIs: cotações, indicadores fundamentalistas (P/VP, DY), relatórios gerenciais e histórico de proventos.'
  name: ASL Tecnologia LTDA Fundos Imobiliários API
  slug: brapi-fundos-imobili-rios-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: Consulte contratos, cadeias EOD negociadas e histórico de opções.
  name: ASL Tecnologia LTDA Opções API
  slug: brapi-op-es-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: The Opções sobre Futuros API from ASL Tecnologia LTDA, for opções sobre futuros.
  name: ASL Tecnologia LTDA Opções sobre Futuros API
  slug: brapi-op-es-sobre-futuros-api
- baseURL: https://brapi.dev
  baseurl_source: declared
  description: Ferramentas auxiliares para descobrir ativos disponíveis e verificar a saúde da API.
  name: ASL Tecnologia LTDA Utilitários API
  slug: brapi-utilit-rios-api
artifact_total: 113
collections:
- collection_type: open
  name: brapi Criptomoedas API
  slug: open-brapi-criptomoedas-api
- collection_type: open
  name: brapi Criptomoedas Fiis API
  slug: open-brapi-fiis-api
- collection_type: open
  name: brapi Criptomoedas Inflacao API
  slug: open-brapi-inflacao-api
- collection_type: open
  name: brapi Criptomoedas Moedas API
  slug: open-brapi-moedas-api
- collection_type: open
  name: brapi Criptomoedas Opcoes API
  slug: open-brapi-opcoes-api
- collection_type: open
  name: brapi Criptomoedas Quote API
  slug: open-brapi-quote-api
- collection_type: open
  name: brapi Criptomoedas Taxa Basica De Juros API
  slug: open-brapi-taxa-basica-de-juros-api
- collection_type: open
  name: brapi API
  slug: open-brapi
common:
- group: agent
  href: https://artifacts.apis.io/brapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://brapi.dev/versioning.md
- group: design
  href: https://artifacts.apis.io/brapi/lifecycle/brapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brapi/rules/brapi-rules.yml
  title: ''
  type: Spectral
  url: rules/brapi-rules.yml
- group: design
  href: https://artifacts.apis.io/brapi/json-ld/brapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/brapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/brapi/vocabulary/brapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brapi/data-model/brapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brapi-data-model.yml
- group: auth
  href: https://artifacts.apis.io/brapi/security/brapi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/brapi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/brapi/errors/brapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brapi/conformance/brapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brapi-conformance.yml
- group: other
  href: https://artifacts.apis.io/brapi/overlays/brapi-a-es-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brapi-a-es-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/brapi/llms/brapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/brapi/mcp/brapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brapi/well-known/brapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/brapi/hosts/brapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/brapi/vendors/brapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/brapi/packages/brapi-packages.yml
  title: ''
  type: SDKs
  url: packages/brapi-packages.yml
- group: build
  href: https://artifacts.apis.io/brapi/packages/brapi-packages.yml
  title: ''
  type: Packages
  url: packages/brapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brapi.dev/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brapi.dev/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://brapi.dev/news
- group: start
  title: ''
  type: Login
  url: https://brapi.dev/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://brapi.dev/developers
- group: auth
  href: https://artifacts.apis.io/brapi/authentication/brapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brapi-authentication.yml
- group: other
  href: https://artifacts.apis.io/brapi/capabilities/brapi-capability-edges.yml
  title: brapi Business Capability Map
  type: CapabilityMap
  url: capabilities/brapi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/brapi/plans/brapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brapi/rate-limits/brapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brapi/finops/brapi-finops.yml
  title: ''
  type: FinOps
  url: finops/brapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/brapi/agentic-access/brapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brapi/security/brapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brapi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brapi/security/brapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brapi-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brapi-dev
- group: company
  title: ''
  type: Website
  url: https://brapi.dev
- group: docs
  title: ''
  type: Documentation
  url: https://brapi.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://brapi.dev/pricing
- group: auth
  title: ''
  type: Authentication
  url: https://brapi.dev/docs
- group: agent
  title: ''
  type: LlmsText
  url: https://brapi.dev/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://brapi.dev/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/brapi-dev/brapi-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://brapi.dev/.well-known/agent-skills/index.json
created: '2025-03-01'
description: ASL Tecnologia LTDA operates brapi.dev, a Brazilian financial data REST API that aggregates public market information from B3 (stock exchange), CVM (securities commission), and Banco Central (central bank). It delivers delayed and historical stock quotes, fundamentals, dividends, cryptocurrency prices in BRL, foreign exchange rates, and macroeconomic indicators such as IPCA, IGPM, and SELIC. Data updates every 30 minutes on the Free tier, 15 minutes on Startup, and 5 minutes on Pro, with subscription plans ranging from Free to Business, providing developers with reliable, open-source‑style access to Brazil’s financial markets.
finops:
- has_sources: false
  method: generated
  name: ASL Tecnologia LTDA Finops
  primary_unit: request
  service_category: API
  slug: brapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brapi.png
json_schemas:
- name: CryptoAvailableResponse
  property_count: 1
  slug: brapi-crypto-available-response
- name: CryptoResponseSimple
  property_count: 3
  slug: brapi-crypto-response-simple
- name: CurrencyAvailableResponse
  property_count: 1
  slug: brapi-currency-available-response
- name: CurrencyHistoricalResponse
  property_count: 4
  slug: brapi-currency-historical-response
- name: CurrencyResponseSimple
  property_count: 3
  slug: brapi-currency-response-simple
- name: DictionaryResponse
  property_count: 3
  slug: brapi-dictionary-response
- name: FiagroReport
  property_count: 21
  slug: brapi-fiagro-report
- name: FidcPortfolio
  property_count: 10
  slug: brapi-fidc-portfolio
- name: FiiIndicatorsResponse
  property_count: 3
  slug: brapi-fii-indicators-response
- name: FiiListResponse
  property_count: 4
  slug: brapi-fii-list-response
- name: FiiPortfolioHistoryResponse
  property_count: 3
  slug: brapi-fii-portfolio-history-response
- name: FiiPortfolioResponse
  property_count: 3
  slug: brapi-fii-portfolio-response
- name: FiiPropertiesResponse
  property_count: 3
  slug: brapi-fii-properties-response
- name: FiiReportsResponse
  property_count: 4
  slug: brapi-fii-reports-response
- name: FipReport
  property_count: 13
  slug: brapi-fip-report
- name: FundIndicator
  property_count: 17
  slug: brapi-fund-indicator
- name: FundListItem
  property_count: 23
  slug: brapi-fund-list-item
- name: FundPortfolio
  property_count: 12
  slug: brapi-fund-portfolio
- name: FutureHistoricalResponse
  property_count: 3
  slug: brapi-future-historical-response
- name: FutureListResponse
  property_count: 4
  slug: brapi-future-list-response
- name: FutureOptionAnalyticsHistoryResponse
  property_count: 3
  slug: brapi-future-option-analytics-history-response
- name: FutureOptionAnalyticsResponse
  property_count: 6
  slug: brapi-future-option-analytics-response
- name: FutureOptionChainResponse
  property_count: 6
  slug: brapi-future-option-chain-response
- name: FutureOptionHistoricalResponse
  property_count: 3
  slug: brapi-future-option-historical-response
- name: FutureOptionPositionsHistoryResponse
  property_count: 3
  slug: brapi-future-option-positions-history-response
- name: FutureOptionPositionsResponse
  property_count: 6
  slug: brapi-future-option-positions-response
- name: FutureQuoteResponse
  property_count: 3
  slug: brapi-future-quote-response
- name: FutureSpecsResponse
  property_count: 3
  slug: brapi-future-specs-response
- name: FutureTermStructureResponse
  property_count: 4
  slug: brapi-future-term-structure-response
- name: GenericResponse
  property_count: 0
  slug: brapi-generic-response
- name: InflationAvailableResponse
  property_count: 3
  slug: brapi-inflation-available-response
- name: InflationResponseSimple
  property_count: 3
  slug: brapi-inflation-response-simple
- name: InsiderTransactionResponse
  property_count: 3
  slug: brapi-insider-transaction-response
- name: MacroAvailableResponse
  property_count: 5
  slug: brapi-macro-available-response
- name: MacroSeriesDataResponse
  property_count: 5
  slug: brapi-macro-series-data-response
- name: MacroSeriesLatestResponse
  property_count: 5
  slug: brapi-macro-series-latest-response
- name: OptionAnalyticsHistoryResponse
  property_count: 3
  slug: brapi-option-analytics-history-response
- name: OptionAnalyticsResponse
  property_count: 6
  slug: brapi-option-analytics-response
- name: OptionPositionsHistoryResponse
  property_count: 3
  slug: brapi-option-positions-history-response
- name: OptionPositionsResponse
  property_count: 6
  slug: brapi-option-positions-response
- name: OptionSeriesResponse
  property_count: 7
  slug: brapi-option-series-response
- name: OptionStrikesResponse
  property_count: 7
  slug: brapi-option-strikes-response
- name: PrimeRateAvailableResponse
  property_count: 3
  slug: brapi-prime-rate-available-response
- name: PrimeRateResponseSimple
  property_count: 3
  slug: brapi-prime-rate-response-simple
- name: QuoteListResponse
  property_count: 11
  slug: brapi-quote-list-response
- name: QuoteTickersResponse
  property_count: 4
  slug: brapi-quote-tickers-response
- name: SdkLinks
  property_count: 2
  slug: brapi-sdk-links
- name: StockBalanceSheetResponse
  property_count: 3
  slug: brapi-stock-balance-sheet-response
- name: StockIncomeStatementResponse
  property_count: 3
  slug: brapi-stock-income-statement-response
- name: StockProfileResponse
  property_count: 3
  slug: brapi-stock-profile-response
- name: StockStatisticsResponse
  property_count: 3
  slug: brapi-stock-statistics-response
- name: StockValueAddedResponse
  property_count: 3
  slug: brapi-stock-value-added-response
- name: TickerCoverageResponse
  property_count: 3
  slug: brapi-ticker-coverage-response
- name: TickerListResponse
  property_count: 6
  slug: brapi-ticker-list-response
- name: TickerRenamesResponse
  property_count: 4
  slug: brapi-ticker-renames-response
- name: TickerResolveResponse
  property_count: 3
  slug: brapi-ticker-resolve-response
- name: TreasuryIndicatorsHistoryResponse
  property_count: 3
  slug: brapi-treasury-indicators-history-response
- name: TreasuryIndicatorsResponse
  property_count: 3
  slug: brapi-treasury-indicators-response
- name: TreasuryListResponse
  property_count: 4
  slug: brapi-treasury-list-response
- name: UserUsageResponse
  property_count: 3
  slug: brapi-user-usage-response
jsonld:
- class_count: 120
  name: Brapi Context
  property_count: 438
  slug: brapi-context
layout: provider
mcp_servers:
- description: Remote MCP server at brapi.dev over HTTP; 77 tools listed.
  name: ASL Tecnologia LTDA MCP Server
  slug: brapi
modified: '2026-05-19'
name: ASL Tecnologia LTDA
nav: Providers
network: true
overview: 'ASL Tecnologia LTDA publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including brapi Criptomoedas API, brapi Fiis API, brapi Inflacao API, and 31 more. Tagged areas include Finance, Brazilian Financial Data, Stock Market, Investment, and Economic Indicators.


  The ASL Tecnologia LTDA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ASL Tecnologia LTDA''s developer surface includes authentication, documentation, pricing, engineering blog, and 36 more developer resources.'
plans:
- name: ASL Tecnologia LTDA Plans Pricing
  plan_count: 4
  slug: brapi-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 6
  name: ASL Tecnologia LTDA Rate Limits
  slug: brapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ASL Tecnologia LTDA API Rules
  rule_count: 64
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 14
  slug: brapi-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 57.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.59
  coverage:
    artifact_dirs: 35
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 45.8
    discoverability: 78.3
    operational_transparency: 50.0
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 53.3
      total: 30
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/brapi/brapi-2026-06-20T173642.png
security:
- kind: authentication
  name: ASL Tecnologia LTDA Authentication
  slug: brapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ASL Tecnologia LTDA Domain Security
  slug: brapi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ASL Tecnologia LTDA Vulnerability Disclosure
  slug: brapi-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: get-tickers
  slug: brapi-get-tickers
  url: https://artifacts.apis.io/brapi/skills/brapi-get-tickers.md
slug: brapi
tags:
- Finance
- Brazilian Financial Data
- Stock Market
- Investment
- Economic Indicators
- Cryptocurrency
website: https://brapi.dev
---
