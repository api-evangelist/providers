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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for SWTCH Energy services, discovered at https://shop.swtchenergy.com/api/graphql
  name: SWTCH Energy GraphQL API
  slug: swtch-energy-graphql-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/swtch/llms/swtch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swtch-llms.txt
- group: agent
  href: https://artifacts.apis.io/swtch/well-known/swtch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swtch-well-known.yml
- group: other
  href: https://artifacts.apis.io/swtch/hosts/swtch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swtch-hosts.yml
- group: other
  href: https://artifacts.apis.io/swtch/vendors/swtch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swtch-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.swtchenergy.com/hc/
- group: auth
  title: ''
  type: Security
  url: https://swtchenergy.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swtchenergy.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://swtchenergy.com/blog
- group: auth
  href: https://artifacts.apis.io/swtch/security/swtch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/swtch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/swtch/security/swtch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swtch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swtchenergy.com
created: '2026-12-18'
description: SWTCH Energy provides EV charging solutions for multi-tenant properties across North America. It offers load management, 24/7 monitoring, and a growing network of chargers, serving commercial, residential, and fleet customers with reliable, scalable infrastructure.
image: https://swtchenergy.com/uploads/2023/03/SWTCH_GreenP-03_0353-s.jpg
layout: provider
modified: '2026-12-18'
name: SWTCH Energy
nav: Providers
network: true
overview: 'SWTCH Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include EV Charging, Property Solutions, Charging-as-a-Service, Load Management, and OCPP.


  SWTCH Energy''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.62
      facet: regulatory
      mean: 13.2
      score: 17.3
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SWTCH Energy Domain Security
  slug: swtch-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: SWTCH Energy Trust Center
  slug: swtch-trust-center
  summary_line: trust center published
slug: swtch
tags:
- EV Charging
- Property Solutions
- Charging-as-a-Service
- Load Management
- OCPP
- Hardware
- Installation Services
website: https://swtchenergy.com
---
