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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/crowdvolt/llms/crowdvolt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crowdvolt-llms.txt
- group: other
  href: https://artifacts.apis.io/crowdvolt/hosts/crowdvolt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crowdvolt-hosts.yml
- group: other
  href: https://artifacts.apis.io/crowdvolt/vendors/crowdvolt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crowdvolt-vendors.yml
- group: auth
  href: https://artifacts.apis.io/crowdvolt/security/crowdvolt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdvolt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crowdvolt.com/
- group: company
  title: ''
  type: Blog
  url: https://www.crowdvolt.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.crowdvolt.com/help_center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crowdvolt.com/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crowdvolt.com/terms_of_service/privacy_policy
- group: company
  title: ''
  type: Careers
  url: https://www.crowdvolt.com/careers
- group: company
  title: ''
  type: About
  url: https://www.crowdvolt.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crowdvolt
created: '2026-12-14'
description: 'CrowdVolt is a Y Combinator-backed social platform for going out: people use its website and mobile app to discover nightlife and to buy and sell tickets to club nights, parties, concerts and festivals, with sellers able to list tickets above or below face value. It covers cities such as New York, Miami, Chicago, Los Angeles, San Francisco and San Diego. No public developer API or documentation is advertised on its site.'
image: https://www.crowdvolt.com/og/crowdvolt-glass-black.png
layout: provider
modified: '2026-12-14'
name: CrowdVolt
nav: Providers
network: true
overview: 'CrowdVolt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ticketing, Event, Nightlife, and Marketplace.


  CrowdVolt''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: CrowdVolt Plans Pricing
  plan_count: 0
  slug: crowdvolt-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: CrowdVolt Rate Limits
  slug: crowdvolt-rate-limits
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CrowdVolt Domain Security
  slug: crowdvolt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crowdvolt
tags:
- Company
- Ticketing
- Event
- Nightlife
- Marketplace
- Consumer
- Mobile App
website: https://www.crowdvolt.com/
---
