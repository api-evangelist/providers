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
api_count: 1
apis:
- description: Priva provides smart horticulture and building management solutions, leveraging IoT, data analytics, and automation to optimize climate control, water management, energy efficiency, and indoor growing
  name: Priva API
  slug: priva-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/priva/llms/priva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/priva-llms.txt
- group: auth
  href: https://artifacts.apis.io/priva/well-known/priva-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/priva-security.txt
- group: auth
  href: https://artifacts.apis.io/priva/well-known/priva-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/priva-my-security.txt
- group: auth
  href: https://artifacts.apis.io/priva/well-known/priva-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/priva-help-security.txt
- group: agent
  href: https://artifacts.apis.io/priva/well-known/priva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/priva-well-known.yml
- group: other
  href: https://artifacts.apis.io/priva/hosts/priva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/priva-hosts.yml
- group: other
  href: https://artifacts.apis.io/priva/vendors/priva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/priva-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.priva.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.priva.com/
- group: auth
  title: ''
  type: Security
  url: https://www.priva.com/compliance/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.priva.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.priva.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.priva.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.priva.com/
- group: auth
  href: https://artifacts.apis.io/priva/security/priva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/priva-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/priva/security/priva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/priva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.priva.com/
coverage:
  checked: '2026-11-09'
  detail: Priva offers hardware and services without a public developer API.
  evidence:
  - status: 200
    url: https://www.priva.com/
  reason: tenant-only
  state: none
created: '2026-11-09'
description: Priva provides smart horticulture and building management solutions, leveraging IoT, data analytics, and automation to optimize climate control, water management, energy efficiency, and indoor growing environments. Their portfolio includes greenhouse climate controllers, digital services, building automation platforms, and sustainability tools aimed at reducing resource consumption and improving operational performance for growers and facility managers worldwide.
image: https://www.priva.com/media/wdsptubn/priva-campus-1.jpg?width=1200&amp;height=630&amp;quality=85
layout: provider
modified: '2026-11-09'
name: Priva
nav: Providers
network: true
overview: 'Priva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart Horticulture, Building Automation, IoT, and Sustainability.


  Priva''s developer surface includes support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 17.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Priva Domain Security
  slug: priva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Priva Vulnerability Disclosure
  slug: priva-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: priva
tags:
- Company
- Smart Horticulture
- Building Automation
- IoT
- Sustainability
website: https://www.priva.com/
---
