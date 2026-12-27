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
  href: https://artifacts.apis.io/wattvision/plans/wattvision-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wattvision-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wattvision/llms/wattvision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wattvision-llms.txt
- group: other
  href: https://artifacts.apis.io/wattvision/hosts/wattvision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wattvision-hosts.yml
- group: other
  href: https://artifacts.apis.io/wattvision/vendors/wattvision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wattvision-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.wattvision.com/auth/login
- group: auth
  href: https://artifacts.apis.io/wattvision/security/wattvision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wattvision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wattvision.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.wattvision.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wattvision.readme.io/reference/api-overview
- group: docs
  title: ''
  type: APIReference
  url: https://wattvision.readme.io/reference/api-overview
- group: company
  title: ''
  type: Blog
  url: https://www.wattvision.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wattvision.com/plans
- group: operate
  title: ''
  type: Support
  url: https://www.wattvision.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wattvision.com/info/privacy_and_terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wattvision.com/info/privacy_and_terms
coverage:
  checked: '2026-11-16'
  detail: API documentation is public but all API calls require an API key and sensor ID, with no unauthenticated endpoint.
  evidence:
  - status: 200
    url: https://wattvision.readme.io/reference/api-overview
  reason: auth-required
  state: gated
created: '2026-11-16'
description: Wattvision provides live energy monitoring and tenant billing solutions for properties using EKM and Rainforest electricity meters. Their platform visualizes real‑time consumption, generates detailed usage reports, and creates accurate, automated tenant invoices without requiring additional hardware. With features like alerts, solar‑net metering support, and customizable rate plans, Wattvision helps property managers and owners reduce energy costs and streamline billing processes.
image: https://www.wattvision.com/zimg/front_images/bill_pdf_2026.png
layout: provider
modified: '2026-11-16'
name: Wattvision
nav: Providers
network: true
overview: 'Wattvision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Monitoring, Billing, and Software-as-a-Service.


  Wattvision''s developer surface includes documentation, API reference, engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Wattvision Plans Pricing
  plan_count: 2
  slug: wattvision-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.4
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wattvision Domain Security
  slug: wattvision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wattvision
tags:
- Company
- Energy
- Monitoring
- Billing
- Software-as-a-Service
- Property Management
website: https://wattvision.com/
---
