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
- group: other
  href: https://artifacts.apis.io/carrier1/hosts/carrier1-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carrier1-hosts.yml
- group: other
  href: https://artifacts.apis.io/carrier1/vendors/carrier1-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carrier1-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://carrier1.com/security
- group: auth
  href: https://artifacts.apis.io/carrier1/security/carrier1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carrier1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carrier1.com/
- group: docs
  title: ''
  type: Documentation
  url: https://carrier1.com/platform
- group: docs
  title: ''
  type: APIReference
  url: https://carrier1.com/vault
- group: start
  title: ''
  type: GettingStarted
  url: https://carrier1.com/roi
- group: operate
  title: ''
  type: Support
  url: https://carrier1.com/contact
- group: company
  title: ''
  type: Blog
  url: https://carrier1.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carrier1.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carrier1.com/terms
created: '2026-11-15'
description: Carrier1 provides a unified freight execution platform that connects brokers, carriers, and drivers through a single API-driven layer. It automates tendering, status updates, proof of delivery, and payment, reducing days‑long settlement cycles to hours. The solution includes a Vault for brokers, a TMS for carriers, and a Driive app for drivers, all integrated with identity, compliance, and financing features. Carrier1 aims to eliminate fragmented email, PDF, and phone‑based processes, delivering faster cash flow, lower DSO, and improved operational efficiency for the freight ecosystem.
image: https://carrier1.com/og-image.jpg?v=c913cfe7bf
layout: provider
modified: '2026-11-15'
name: Carrier1
nav: Providers
network: true
overview: 'Carrier1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight, Logistics, and Platform.


  Carrier1''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 7 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 39.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Carrier1 Domain Security
  slug: carrier1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carrier1
tags:
- Company
- Freight
- Logistics
- Platform
website: https://carrier1.com/
---
