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
  href: https://artifacts.apis.io/protect-my-ministry/hosts/protect-my-ministry-hosts.yml
  title: ''
  type: Hosts
  url: hosts/protect-my-ministry-hosts.yml
- group: other
  href: https://artifacts.apis.io/protect-my-ministry/vendors/protect-my-ministry-vendors.yml
  title: ''
  type: Vendors
  url: vendors/protect-my-ministry-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.protectmyministry.com/signup/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.protectmyministry.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.protectmyministry.com/blog/
- group: auth
  href: https://artifacts.apis.io/protect-my-ministry/security/protect-my-ministry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protect-my-ministry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://protectmyministry.com/
- group: operate
  title: ''
  type: Support
  url: https://support.protectmyministry.com/hc/en-us
coverage:
  checked: '2026-11-16'
  detail: The website renders content via JavaScript and provides no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.protectmyministry.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Protect My Ministry provides comprehensive background check services tailored for churches and ministries. Their offerings include volunteer screening, continuous monitoring, church screening, and individual background checks, helping faith-based organizations ensure safety and compliance. The platform also offers resources such as instructional videos, webinars, and policy guidelines to support ministries in implementing effective screening programs.
layout: provider
modified: '2026-11-16'
name: Protect My Ministry
nav: Providers
network: true
overview: 'Protect My Ministry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Background Checks, Church Screening, Volunteer Screening, Child Safety Training, and Risk Management.


  Protect My Ministry''s developer surface includes signup flow, engineering blog, support, and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Protect My Ministry Domain Security
  slug: protect-my-ministry-domain-security
  summary_line: TLSv1.3 · DMARC
slug: protect-my-ministry
tags:
- Background Checks
- Church Screening
- Volunteer Screening
- Child Safety Training
- Risk Management
- Screening Policy
website: https://protectmyministry.com/
---
