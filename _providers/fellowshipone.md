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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fellowshipone.com/legal/terms-of-use/
- group: other
  href: https://artifacts.apis.io/fellowshipone/hosts/fellowshipone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fellowshipone-hosts.yml
- group: other
  href: https://artifacts.apis.io/fellowshipone/vendors/fellowshipone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fellowshipone-vendors.yml
- group: build
  href: https://artifacts.apis.io/fellowshipone/packages/fellowshipone-packages.yml
  title: ''
  type: SDKs
  url: packages/fellowshipone-packages.yml
- group: build
  href: https://artifacts.apis.io/fellowshipone/packages/fellowshipone-packages.yml
  title: ''
  type: Packages
  url: packages/fellowshipone-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.fellowshipone.com/login/
- group: auth
  href: https://artifacts.apis.io/fellowshipone/security/fellowshipone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fellowshipone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fellowshipone.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fellowshipone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fellowshipone.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fellowshipone.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.fellowshipone.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fellowshipone.com/legal/privacy-policy/
created: '2026-11-16'
description: FellowshipOne provides cloud‑based church management software that helps congregations handle membership, accounting, online giving, worship planning, and mobile engagement. The platform offers tools for small churches to multi‑campus ministries, integrating background checks, website hosting, and a mobile app called MinistryOne. Over 4,000 churches use FellowshipOne, processing billions in charitable contributions and supporting thousands of active monthly users.
layout: provider
modified: '2026-11-16'
name: FellowshipOne
nav: Providers
network: true
overview: 'FellowshipOne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Church, Software, Management, Cloud, and Non-Profit.


  FellowshipOne''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FellowshipOne Domain Security
  slug: fellowshipone-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fellowshipone
tags:
- Church
- Software
- Management
- Cloud
- Non-Profit
website: https://fellowshipone.com/
---
