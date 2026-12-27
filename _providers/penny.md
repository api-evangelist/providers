---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/penny/hosts/penny-hosts.yml
  title: ''
  type: Hosts
  url: hosts/penny-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pennypension.com/legal/terms-and-documents
- group: operate
  title: ''
  type: Support
  url: https://pennypension.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pennypension.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/penny/security/penny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pennypension.com/
- group: other
  href: https://artifacts.apis.io/penny/privacy/penny-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/penny-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/penny/eligibility/penny-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/penny-eligibility.yml
coverage:
  checked: '2026-10-29'
  detail: No public API or developer program is offered on the company's website.
  evidence:
  - status: 200
    url: https://pennypension.com/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Penny (operating as Penny Pension) is a fintech platform that consolidates users' pension accounts into a single mobile application, enabling effortless tracking, protection, and planning for retirement. The service offers secure aggregation of pension data, personalized insights, and tools to help users make informed decisions about their future financial wellbeing. Users can download the app to start managing their pensions in one place.
image: https://framerusercontent.com/assets/HVxxcUCbsQQ9FkqbqkoVprPROaw.jpg
layout: provider
modified: '2026-10-29'
name: Penny
nav: Providers
network: true
overview: 'Penny is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Retirement, Pensions, Mobile App, and Financial Planning.


  Penny''s developer surface includes support and 7 more developer resources.'
plans:
- name: Penny Plans Pricing
  plan_count: 0
  slug: penny-plans-pricing
random_paper: 34
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.62
  coverage:
    artifact_dirs: 21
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/penny/penny-2026-11-03T141114.png
security:
- kind: authentication
  name: Penny Authentication
  slug: penny-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Penny Domain Security
  slug: penny-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: penny
tags:
- Fintech
- Retirement
- Pensions
- Mobile App
- Financial Planning
website: https://pennypension.com/
---
