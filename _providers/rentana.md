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
  href: https://artifacts.apis.io/rentana/llms/rentana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentana-llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rentana.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rentana.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rentana.io/blog/pricing-revenue-management
- group: company
  title: ''
  type: Newsroom
  url: https://www.rentana.io/press
- group: company
  title: ''
  type: Blog
  url: https://www.rentana.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rentana.io/collections/8725099483-implementation_onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://help.rentana.io/
- group: other
  href: https://artifacts.apis.io/rentana/hosts/rentana-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rentana-hosts.yml
- group: other
  href: https://artifacts.apis.io/rentana/vendors/rentana-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rentana-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rentana/security/rentana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rentana.io
created: '2026-12-20'
description: Rentana provides AI‑powered rent optimization software that helps property owners and managers maximize revenue, occupancy, and tenant satisfaction. The platform uses predictive analytics, dynamic pricing, renewal optimization, and automated reporting to deliver data‑driven insights and streamline leasing workflows. Rentana’s solution integrates with property management systems and offers a user‑friendly dashboard for real‑time performance monitoring.
layout: provider
modified: '2026-12-20'
name: Rentana
nav: Providers
network: true
overview: 'Rentana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Artificial Intelligence, Software-as-a-Service, Property Management, and Optimization.


  Rentana''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 53.6
    operational_transparency: 14.3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rentana Domain Security
  slug: rentana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rentana
tags:
- Real Estate
- Artificial Intelligence
- Software-as-a-Service
- Property Management
- Optimization
website: https://www.rentana.io
---
