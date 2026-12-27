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
api_count: 1
apis:
- description: API reference for SimpleFatoora invoicing platform
  name: SimpleFatoora API
  slug: simplefatoora-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/simplefatoora-com/llms/simplefatoora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simplefatoora-com-llms.txt
- group: other
  href: https://artifacts.apis.io/simplefatoora-com/hosts/simplefatoora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simplefatoora-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simplefatoora.com/privacypolicy
- group: auth
  href: https://artifacts.apis.io/simplefatoora-com/security/simplefatoora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simplefatoora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simplefatoora.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://simplefatoora.com/pricing
- group: build
  title: ''
  type: Integration
  url: https://simplefatoora.com/integration
- group: operate
  title: ''
  type: Contact
  url: https://simplefatoora.com/contactus
- group: operate
  title: ''
  type: FAQ
  url: https://simplefatoora.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://simplefatoora.com/blog
created: '2026-11-24'
description: سمبل فاتورة منصة فوترة إلكترونية متوافقة مع زاتكا المرحلة الثانية وضريبة القيمة المضافة، مع تكاملات شوبيفاي ووكومرس وواجهة API للأعمال في السعودية. توفر إنشاء وإدارة الفواتير، تقارير المبيعات، وإمكانية ربط المتاجر الإلكترونية لتوليد الفواتير تلقائياً، مع دعم QR للفاتورة الإلكترونية.
image: https://simplefatoora.com/assets/og-image.png
layout: provider
modified: '2026-11-24'
name: Future Base For Information Technology
nav: Providers
network: true
overview: 'Future Base For Information Technology is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invoicing, Software-as-a-Service, Saudi Arabia, and E-Commerce.


  Future Base For Information Technology''s developer surface includes pricing, FAQ, engineering blog, and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Future Base For Information Technology Domain Security
  slug: simplefatoora-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: simplefatoora-com
tags:
- Company
- Invoicing
- Software-as-a-Service
- Saudi Arabia
- E-Commerce
website: https://simplefatoora.com/
---
