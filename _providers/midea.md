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
  href: https://artifacts.apis.io/midea/hosts/midea-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/midea-hosts.yml
- group: other
  href: https://artifacts.apis.io/midea/vendors/midea-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/midea-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.midea.com/global/news
- group: start
  title: ''
  type: Login
  url: https://www.midea.com/us/login
- group: auth
  href: https://artifacts.apis.io/midea/security/midea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.midea.com/us
- group: docs
  title: ''
  type: Documentation
  url: https://www.midea.com/us/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.midea.com/us/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.midea.com/us/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.midea.com/us/support
- group: company
  title: ''
  type: Blog
  url: https://www.midea.com/us/homestead
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI or other machine-readable contract found at https://api.midea.com/openapi.json (connection failed).
  evidence:
  - status: connection-failed
    url: https://api.midea.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Midea is a global home appliance and smart solutions provider offering a wide range of energy-efficient refrigerators, microwaves, air conditioners, dishwashers, and other innovative products for modern households in the United States and worldwide. The company focuses on smart, connected home technologies and sustainable design.
image: https://web-res.midea.com/content/dam/midea-aem/system/Midea-logo-2x.png
layout: provider
modified: '2026-12-21'
name: Midea
nav: Providers
network: true
overview: 'Midea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Appliances, Smart Solutions, IoT, Consumer Electronics, and United States.


  Midea''s developer surface includes documentation, support, engineering blog, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Midea Domain Security
  slug: midea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: midea
tags:
- Home Appliances
- Smart Solutions
- IoT
- Consumer Electronics
- United States
website: https://www.midea.com/us
---
