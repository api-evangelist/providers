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
  href: https://artifacts.apis.io/perkbox/vendors/perkbox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perkbox-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perkbox/well-known/perkbox-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perkbox-help-security.txt
- group: agent
  href: https://artifacts.apis.io/perkbox/well-known/perkbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perkbox-well-known.yml
- group: other
  href: https://artifacts.apis.io/perkbox/hosts/perkbox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perkbox-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.perkbox.com/our-story/trust
- group: operate
  title: ''
  type: Support
  url: https://help.perkbox.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perkbox.com/policies/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.perkbox.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.perkbox.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.perkbox.com/
- group: auth
  href: https://artifacts.apis.io/perkbox/security/perkbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perkbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.perkbox.com
coverage:
  checked: '2026-12-18'
  detail: Help centre pages are JavaScript‑rendered and provide no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://help.perkbox.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Perkbox provides a global employee benefits and rewards platform that helps businesses centralise, attract, retain and support their workforce through wellbeing, perks, recognition and savings programmes. The service offers a single app for employees to access benefits, discounts, health resources and peer‑to‑peer recognition, aiming to improve engagement and productivity across organisations worldwide.
image: https://www-assets.perkbox.com/media/19582/i960/d81619b2d9b6bcbb3e30.png
layout: provider
modified: '2026-12-18'
name: Perkbox
nav: Providers
network: true
overview: 'Perkbox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Benefits, Rewards, Human Resources, and Software-as-a-Service.


  Perkbox''s developer surface includes support, pricing, engineering blog, documentation, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 18.8
      score: 17.2
      weight: 0.15
    base: 15.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perkbox Domain Security
  slug: perkbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perkbox
tags:
- Company
- Employee Benefits
- Rewards
- Human Resources
- Software-as-a-Service
website: https://www.perkbox.com
---
