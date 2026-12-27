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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cafe/hosts/cafe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cafe-hosts.yml
- group: other
  href: https://artifacts.apis.io/cafe/vendors/cafe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cafe-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://at.cafe/press
- group: auth
  href: https://artifacts.apis.io/cafe/security/cafe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cafe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cafe/security/cafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://at.cafe
- group: docs
  title: ''
  type: Documentation
  url: https://at.cafe/features/integrations#public-api
- group: commercial
  title: ''
  type: Pricing
  url: https://at.cafe/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://at.cafe/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://at.cafe/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://at.cafe/contact-sales
coverage:
  checked: '2026-12-13'
  detail: The site https://cafe.com/ returns a standard web page with no developer documentation or API references.
  evidence:
  - status: 200
    url: https://cafe.com/
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Café provides a workplace engagement hub that helps organizations connect employees through events, communities, and shared purpose. The platform enables cross‑collaboration, builds human connection, and offers tools for building a vibrant company culture in a single SaaS solution. It is designed for modern HR teams seeking to boost engagement, improve internal communication, and foster a sense of belonging among staff across locations.
layout: provider
modified: '2026-12-13'
name: Café
nav: Providers
network: true
overview: 'Café is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Café''s developer surface includes documentation, pricing, support, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 12.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Café Domain Security
  slug: cafe-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Café Trust Center
  slug: cafe-trust-center
  summary_line: trust center published
slug: cafe
tags:
- Company
website: https://at.cafe
---
