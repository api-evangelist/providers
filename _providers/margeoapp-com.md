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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Margeo provides a SaaS solution for resellers on platforms like Vinted, Leboncoin, and eBay, helping calculate net margins, manage stock, track sales, and handle fiscal obligations.
  name: Margeo API
  slug: margeo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/margeoapp-com/plans/margeoapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/margeoapp-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/margeoapp-com/llms/margeoapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/margeoapp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/margeoapp-com/well-known/margeoapp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/margeoapp-com-security.txt
- group: agent
  href: https://artifacts.apis.io/margeoapp-com/well-known/margeoapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/margeoapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/margeoapp-com/hosts/margeoapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/margeoapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/margeoapp-com/vendors/margeoapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/margeoapp-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://margeoapp.com/en/security/
- group: auth
  href: https://artifacts.apis.io/margeoapp-com/security/margeoapp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/margeoapp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/margeoapp-com/security/margeoapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/margeoapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://margeoapp.com/
- group: company
  title: ''
  type: Blog
  url: https://margeoapp.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://margeoapp.com/tarifs/
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.margeoapp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Margeo provides a SaaS solution for resellers on platforms like Vinted, Leboncoin, and eBay, helping them calculate real net margins before purchase, manage stock, track sales, and handle fiscal obligations such as ACRE and micro‑enterprise taxes. The tool offers free starter plans and paid Pro subscriptions, includes AI‑powered pricing assistance via Claude, and supports offline use for flea‑market sellers.
image: https://margeoapp.com/assets/og/og-image-2026.jpg
layout: provider
modified: '2026-11-17'
name: Margeo
nav: Providers
network: true
overview: 'Margeo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Reseller, Marketplace, Margin Calculator, and Fiscal Compliance.


  Margeo''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Margeo Plans Pricing
  plan_count: 3
  slug: margeoapp-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/margeoapp-com/margeoapp-com-2026-12-08T230104.png
security:
- kind: domain-security
  name: Margeo Domain Security
  slug: margeoapp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Margeo Vulnerability Disclosure
  slug: margeoapp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: margeoapp-com
tags:
- Software-as-a-Service
- Reseller
- Marketplace
- Margin Calculator
- Fiscal Compliance
- Artificial Intelligence
website: https://margeoapp.com/
---
