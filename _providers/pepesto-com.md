---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time product catalogs, live pricing, promotions and nutrition data across 28 European supermarkets.
  name: Grocery Data API
  slug: grocery-data-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pepesto-com/plans/pepesto-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pepesto-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pepesto-com/components/pepesto-com-components.yml
  title: ''
  type: Components
  url: components/pepesto-com-components.yml
- group: design
  href: https://artifacts.apis.io/pepesto-com/conventions/pepesto-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pepesto-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pepesto-com/authentication/pepesto-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pepesto-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/pepesto-com/hosts/pepesto-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pepesto-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pepesto-com/vendors/pepesto-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pepesto-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pepesto-com/security/pepesto-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepesto-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pepesto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pepesto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pepesto.com/supermarkets/
- group: docs
  title: ''
  type: APIReference
  url: https://www.pepesto.com/ai-grocery-shopping-agent/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pepesto.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.pepesto.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.pepesto.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pepesto.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pepesto.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pepesto.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pepesto-solutions/
- group: commercial
  href: https://artifacts.apis.io/pepesto-com/terms/pepesto-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pepesto-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pepesto-com/privacy/pepesto-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pepesto-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pepesto-com/eligibility/pepesto-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pepesto-com-eligibility.yml
coverage:
  checked: '2026-10-31'
  detail: The provider's public documentation pages describe the API but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://www.pepesto.com/ai-grocery-shopping-agent/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Pepesto offers a unified API that aggregates live grocery pricing and product data across Europe. Covering 28 supermarket chains in 13 countries, the platform provides real‑time catalog information, price comparisons, and dietary filters. Developers can quickly integrate up‑to‑date grocery data into apps, agents, and AI services, enabling seamless shopping experiences and market analytics. The service includes instant API key provisioning, flexible credit packs, and comprehensive documentation for rapid onboarding.
image: https://www.pepesto.com/images/logo.svg
layout: provider
modified: '2026-10-30'
name: pepesto-com
nav: Providers
network: true
overview: 'pepesto-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, European, and Pricing.


  pepesto-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: pepesto-com Plans Pricing
  plan_count: 3
  slug: pepesto-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: pepesto-com Rate Limits
  slug: pepesto-com-rate-limits
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 28.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.12
  coverage:
    artifact_dirs: 24
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pepesto-com/pepesto-com-2026-11-03T141117.png
security:
- kind: authentication
  name: pepesto-com Authentication
  slug: pepesto-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: pepesto-com Domain Security
  slug: pepesto-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pepesto-com
tags:
- Company
- Grocery
- European
- Pricing
website: https://pepesto.com/
---
