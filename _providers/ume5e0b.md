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
  band: agent-aware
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ume5e0b/well-known/ume5e0b-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ume5e0b-well-known.yml
- group: other
  href: https://artifacts.apis.io/ume5e0b/hosts/ume5e0b-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ume5e0b-hosts.yml
- group: other
  href: https://artifacts.apis.io/ume5e0b/vendors/ume5e0b-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ume5e0b-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ume5e0b/security/ume5e0b-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ume5e0b-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ume.com.br/
- group: company
  title: ''
  type: About
  url: https://www.ume.com.br/sobre-a-ume
- group: operate
  title: ''
  type: Support
  url: https://www.ume.com.br/contato
- group: company
  title: ''
  type: News
  url: https://www.ume.com.br/noticias/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ume.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ume.com.br/politica-de-privacidade
- group: company
  title: ''
  type: Careers
  url: https://people.ume.com.br/carreiraS
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/umebr/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/ume.br/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ume_br/videos
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/br/app/ume-cr%C3%A9dito-pix-e-mais/id6633412884
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/ume5e0b
created: '2026-12-24'
description: 'Ume (legal entity Ume Desenvolvimento de Software Ltda., CNPJ 29.311.808/0001-71) is a Brazilian fintech founded in 2019 that gives retailers and store chains the infrastructure to run their own credit operation: digital installment credit (crediario) offered at the point of sale, proprietary AI credit scoring, and payment infrastructure built on Pix, plus a consumer app for credit and Pix. Ume operates as a banking correspondent and funds its credit book through FIDC receivables funds. It is listed on the EquityZen secondary market as "Ume". No public developer API is published on its site.'
image: https://www.ume.com.br/wp-content/uploads/2026/08/cropped-favicon-2-192x192.png
layout: provider
modified: '2026-12-24'
name: Ume
nav: Providers
network: true
overview: 'Ume is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit, Lending, and Buy Now Pay Later.


  Ume''s developer surface includes support, product news, YouTube channel, and 13 more developer resources.'
plans:
- name: Ume Plans Pricing
  plan_count: 0
  slug: ume5e0b-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Ume Rate Limits
  slug: ume5e0b-rate-limits
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 53.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ume Domain Security
  slug: ume5e0b-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ume5e0b
tags:
- Company
- Fintech
- Credit
- Lending
- Buy Now Pay Later
- Retail
- Pix
- Brazil
website: https://www.ume.com.br/
---
