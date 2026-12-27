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
- group: company
  title: ''
  type: Blog
  url: https://xtime.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://xtime.com/resources/feed/
- group: company
  title: ''
  type: Website
  url: https://xtime.com/
- group: company
  title: ''
  type: Blog
  url: https://xtime.com/blog/whats-new/
- group: operate
  title: ''
  type: Support
  url: https://casfx.my.site.com/xtime/s/
- group: start
  title: ''
  type: Login
  url: https://login.xtime.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xtime.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xtime.com/legal/
- group: auth
  title: ''
  type: Security
  url: https://www.coxautoinc.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/xtime/well-known/xtime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xtime-security.txt
- group: agent
  href: https://artifacts.apis.io/xtime/well-known/xtime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xtime-well-known.yml
- group: agent
  href: https://artifacts.apis.io/xtime/llms/xtime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xtime-llms.txt
- group: auth
  href: https://artifacts.apis.io/xtime/security/xtime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xtime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xtime/security/xtime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xtime-domain-security.yml
- group: other
  href: https://artifacts.apis.io/xtime/privacy/xtime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xtime-privacy-policy.yml
created: '2026-07-17'
description: Xtime is Cox Automotive's service experience platform for franchised auto dealerships, combining online appointment scheduling, service-lane check-in, multi-point vehicle inspection, customer communications, service marketing, and payments into one fixed-operations workflow. Part of Cox Automotive since 2014 alongside Dealertrack, VinSolutions, Kelley Blue Book, and vAuto, Xtime integrates with DMS and dealer-website partners through the Cox Automotive ecosystem; it publishes no public self-serve API or developer portal, with partner integration handled via the Cox Automotive Integration Platform.
image: https://xtime.com/wp-content/uploads/sites/2/2024/08/xtime-logo.svg
layout: provider
modified: '2026-10-06'
name: Xtime
nav: Providers
network: true
overview: 'Xtime is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Automotive, Dealership, and Service Scheduling.


  Xtime''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/xtime/xtime-2026-09-02T171158.png
security:
- kind: domain-security
  name: Xtime Domain Security
  slug: xtime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xtime Vulnerability Disclosure
  slug: xtime-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: xtime
tags:
- Company
- Vertical Software
- Automotive
- Dealership
- Service Scheduling
- Vehicle Inspection
- Customer Engagement
- Fixed Operations
website: https://xtime.com/
---
