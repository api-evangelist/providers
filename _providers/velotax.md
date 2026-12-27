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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.velotax.com.br/feed/
- group: company
  title: ''
  type: Website
  url: https://velotax.com.br/
- group: company
  title: ''
  type: Blog
  url: https://blog.velotax.com.br
- group: operate
  title: ''
  type: Support
  url: https://support.velotax.com.br/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://velotax.com.br/politica-de-privacidade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://velotax.com.br/termos-de-uso
- group: agent
  href: https://artifacts.apis.io/velotax/llms/velotax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/velotax-llms.txt
- group: auth
  href: https://artifacts.apis.io/velotax/security/velotax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velotax-domain-security.yml
- group: other
  href: https://artifacts.apis.io/velotax/privacy/velotax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/velotax-privacy-policy.yml
created: '2026-07-17'
description: Velotax is a Brazilian digital-credit fintech (mobile app plus velotax.com.br), operating 100% online, that offers unsecured personal loans and income-tax (IRPF) refund advances, disbursed via Pix within 30 minutes of approval — approving even "negativado" (poor-credit) customers because the anticipated tax refund secures repayment. Founded in 2020 by ex-J.P. Morgan bankers Eduardo Esmanhotto and Victor Savioli, it operates as a banking correspondent in partnership with VIA CAPITAL (a Brazilian Central Bank SCD), holds Reclame Aqui's top RA1000 reputation seal, has 3M+ app downloads, and raised a R$125M Series A in 2025 from QED Investors, Valor Capital and Picus Capital. Velotax is a consumer product and publishes no public developer API or OpenAPI surface.
image: https://velotax.com.br/images/og-homepage.jpg
layout: provider
modified: '2026-10-06'
name: Velotax
nav: Providers
network: true
overview: 'Velotax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Fintech, Lending, and Personal Loans.


  Velotax''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/velotax/velotax-2026-09-02T165618.png
security:
- kind: domain-security
  name: Velotax Domain Security
  slug: velotax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: velotax
tags:
- Company
- Credit
- Fintech
- Lending
- Personal Loans
- Tax
- Brazil
- Consumer Finance
- Pix
website: https://velotax.com.br/
---
