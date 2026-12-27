---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://lastro.co
- group: company
  title: ''
  type: ProductWebsite
  url: https://lais.ai
- group: company
  title: ''
  type: Blog
  url: https://lais.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://suporte.lais.ai
- group: start
  title: ''
  type: Login
  url: https://casa.lais.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lastro.co/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lastro.co/politica-de-privacidade
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lais.ai/
- group: design
  href: https://artifacts.apis.io/lastro/lifecycle/lastro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lastro-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/lastro/mcp/lastro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lastro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lastro/llms/lastro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lastro-llms.txt
- group: agent
  href: https://artifacts.apis.io/lastro/llms/lastro-lais-llms.txt
  title: Lais llms.txt
  type: LLMsTxt
  url: llms/lastro-lais-llms.txt
- group: build
  href: https://artifacts.apis.io/lastro/packages/lastro-packages.yml
  title: ''
  type: Packages
  url: packages/lastro-packages.yml
- group: auth
  href: https://artifacts.apis.io/lastro/security/lastro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastro-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lastro/terms/lastro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lastro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lastro/privacy/lastro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lastro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lastro/eligibility/lastro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lastro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lastro/data-license/lastro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lastro-data-license.yml
created: '2026-07-17'
description: Lastro is a Brazilian proptech company building artificial intelligence for the real estate market. Its product, Lais (lais.ai), is a generative-AI platform for real estate agencies that engages and qualifies inbound leads over WhatsApp and other channels, then follows the customer journey from first contact through to a closed deal — covering property listing and management, marketing and lead generation, pre-qualification, visit scheduling, administrative service and strategic reporting. Human agents and the AI work the same queue inside Casa da Lais, the operator dashboard. Lastro reports more than 1,000 real estate agency customers, over 5 million people served and more than R$ 12 billion in sales volume (VGV) managed in Brazil. The company is backed by Prosus Ventures and QED Investors. Lastro publishes no public developer API; the only programmatic surface found is the Wix platform-provisioned site MCP endpoint on lastro.co.
image: https://static.wixstatic.com/media/f95461_58b762df582a4769ac134f3de7a902a9%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/f95461_58b762df582a4769ac134f3de7a902a9%7Emv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.lastro.co over HTTP; 10 tools listed.
  name: Lastro MCP Server
  slug: lastro
modified: '2026-07-19'
name: Lastro
nav: Providers
network: true
overview: 'Lastro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, Artificial Intelligence, and Brazil.


  Lastro''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 16.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lastro/lastro-2026-07-25T224549.png
security:
- kind: domain-security
  name: Lastro Domain Security
  slug: lastro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lastro
tags:
- Company
- PropTech
- Real Estate
- Artificial Intelligence
- Brazil
- Lead Management
- Conversational AI
- WhatsApp
website: https://lastro.co
---
