---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/upcampo-com-br/plans/upcampo-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upcampo-com-br-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/upcampo-com-br/llms/upcampo-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upcampo-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/upcampo-com-br/hosts/upcampo-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upcampo-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/upcampo-com-br/vendors/upcampo-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upcampo-com-br-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.upcampo.com.br/en/security
- group: auth
  href: https://artifacts.apis.io/upcampo-com-br/security/upcampo-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upcampo-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upcampo.com.br/
- group: company
  title: ''
  type: Blog
  url: https://www.upcampo.com.br/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upcampo.com.br/precos
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upcampo.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upcampo.com.br/politicaprivacidade
- group: operate
  title: ''
  type: Support
  url: https://suporte.upcampo.com.br
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://upcampo.com.br/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: upCampo is a Brazilian agricultural management platform founded in 2019, originating from the Pragueiro pest‑monitoring app (2014). It offers AI‑powered tools for farm operations, finance, and field monitoring, integrating with WhatsApp via the UPí chatbot. The platform serves large and medium farms across Brazil, supporting cotton, seed research, and equipment management, and emphasizes data privacy under LGPD.
image: https://www.upcampo.com.br/og-upcampo.png
layout: provider
modified: '2026-11-27'
name: upCampo
nav: Providers
network: true
overview: 'upCampo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Software-as-a-Service, Artificial Intelligence, Farm Management, and Brazil.


  upCampo''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
plans:
- name: upCampo Plans Pricing
  plan_count: 3
  slug: upcampo-com-br-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: upCampo Domain Security
  slug: upcampo-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upcampo-com-br
tags:
- Agriculture
- Software-as-a-Service
- Artificial Intelligence
- Farm Management
- Brazil
website: https://www.upcampo.com.br/
---
