---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: API for creating and managing short links, QR codes, custom domains, and analytics.
  name: Planck API
  slug: planck-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/planck/plans/planck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planck-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/planck/hosts/planck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/planck-hosts.yml
- group: other
  href: https://artifacts.apis.io/planck/vendors/planck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/planck-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planck.to/legal/terms.html
- group: auth
  title: ''
  type: Security
  url: https://planck.to/blog/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planck.to/legal/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://planck.to/pricing
- group: start
  title: ''
  type: Login
  url: https://planck.to/login
- group: company
  title: ''
  type: Blog
  url: https://planck.to/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://planck.to/blog/setup-planck-spaces-for-scalable-team-link-management
- group: auth
  href: https://artifacts.apis.io/planck/security/planck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planck.to
coverage:
  checked: '2026-12-17'
  detail: API reference page provides HTML docs but no machine‑readable OpenAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://planck.to/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Planck provides a URL shortener and link management platform, offering features such as custom domains, QR code generation, link expiry, password protection, and detailed click tracking. It serves both free users and paid plans starting at $5 per month, targeting individuals and businesses needing reliable short links and analytics. The service emphasizes simplicity, security, and scalability, with an API for programmatic link creation and management.
image: https://planck.to/_xshort/images/og-image.jpg
layout: provider
modified: '2026-12-17'
name: Planck
nav: Providers
network: true
overview: 'Planck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include URL Shorteners, Link Management, API Platform, Analytics, and Software-as-a-Service.


  Planck''s developer surface includes pricing, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: Planck Plans Pricing
  plan_count: 4
  slug: planck-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 22.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.3
  provenance:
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
security:
- kind: domain-security
  name: Planck Domain Security
  slug: planck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: planck
tags:
- URL Shorteners
- Link Management
- API Platform
- Analytics
- Software-as-a-Service
website: https://planck.to
---
