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
- group: agent
  href: https://artifacts.apis.io/auroraconcierge-com-br/llms/auroraconcierge-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auroraconcierge-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/auroraconcierge-com-br/hosts/auroraconcierge-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auroraconcierge-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/auroraconcierge-com-br/vendors/auroraconcierge-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auroraconcierge-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/auroraconcierge-com-br/security/auroraconcierge-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auroraconcierge-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://auroraconcierge.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://www.auroraconcierge.com.br/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.auroraconcierge.com.br/precos
- group: company
  title: ''
  type: Blog
  url: https://www.auroraconcierge.com.br/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auroraconcierge.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auroraconcierge.com.br/privacidade
- group: commercial
  href: https://artifacts.apis.io/auroraconcierge-com-br/terms/auroraconcierge-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auroraconcierge-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auroraconcierge-com-br/privacy/auroraconcierge-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auroraconcierge-com-br-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auroraconcierge-com-br/eligibility/auroraconcierge-com-br-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auroraconcierge-com-br-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/auroraconcierge-com-br/data-license/auroraconcierge-com-br-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/auroraconcierge-com-br-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.com.br/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Aurora Concierge provides specialized home care services in São Paulo, offering personalized nursing, technical, and caregiver support. Clients receive tailored care plans with nursing supervision, flexible scheduling, and transparent pricing. The service includes virtual assistance via the Aura chatbot, detailed proposals sent by email, and digital contracts. Aurora aims to ensure dignified, high-quality care for loved ones at home.
image: https://www.auroraconcierge.com.br/images/og-image.jpg
layout: provider
modified: '2026-11-02'
name: Aurora Concierge
nav: Providers
network: true
overview: 'Aurora Concierge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Care, Healthcare, Brazil, Nursing, and Concierge.


  Aurora Concierge''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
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
  previous_composite: 14.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auroraconcierge-com-br/auroraconcierge-com-br-2026-12-08T193323.png
security:
- kind: domain-security
  name: Aurora Concierge Domain Security
  slug: auroraconcierge-com-br-domain-security
  summary_line: TLSv1.3 · HSTS
slug: auroraconcierge-com-br
tags:
- Home Care
- Healthcare
- Brazil
- Nursing
- Concierge
- Company
website: https://auroraconcierge.com.br/
---
