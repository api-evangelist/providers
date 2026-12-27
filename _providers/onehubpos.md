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
api_count: 1
apis:
- description: API for OneHubPOS POS system
  name: OneHubPOS API
  slug: onehubpos-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/onehubpos/plans/onehubpos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onehubpos-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/onehubpos/hosts/onehubpos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onehubpos-hosts.yml
- group: other
  href: https://artifacts.apis.io/onehubpos/vendors/onehubpos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onehubpos-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://security.onehubpos.com/admin/master/console/
- group: start
  title: ''
  type: GettingStarted
  url: https://onehubpos.com/blog/mastering-pos-setup-for-cloud-kitchens-in-2025-your-ultimate-guide-to-managing-operations
- group: auth
  href: https://artifacts.apis.io/onehubpos/security/onehubpos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onehubpos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onehubpos.com/
- group: company
  title: ''
  type: Blog
  url: https://onehubpos.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://onehubpos.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onehubpos.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onehubpos.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://onehubpos.com/resources
- group: operate
  title: ''
  type: Support
  url: https://onehubpos.com/contact-us
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.onehubpos.com/openapi.json
  - status: 404
    url: https://onehubpos.com/openapi.json
  - status: 404
    url: https://security.onehubpos.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: OneHubPOS provides a cloud‑based point‑of‑sale and operations platform for small businesses such as restaurants and retail stores, offering order management, inventory control, staff scheduling, and integrated payments. It serves quick‑service restaurants, cloud kitchens, liquor stores, pizzerias, bistros and other small retailers in the US and India, and can run on existing hardware.
image: https://cdn.prod.website-files.com/63eeba239292816eca2e6588/65a14d0f763f3549df51ad6d_Hero_img.webp
layout: provider
modified: '2026-12-17'
name: OneHubPOS
nav: Providers
network: true
overview: 'OneHubPOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Point-of-Sale, Restaurant Software, Retail Software, Cloud POS, and Payments Integration.


  OneHubPOS''s developer surface includes sandbox, getting-started guide, engineering blog, pricing, documentation, support, and 7 more developer resources.'
plans:
- name: OneHubPOS Plans Pricing
  plan_count: 2
  slug: onehubpos-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 21.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneHubPOS Domain Security
  slug: onehubpos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onehubpos
tags:
- Point-of-Sale
- Restaurant Software
- Retail Software
- Cloud POS
- Payments Integration
- Small Business
- Order Management
- Inventory
website: https://onehubpos.com/
---
