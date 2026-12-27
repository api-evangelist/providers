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
- group: auth
  href: https://artifacts.apis.io/robco/security/robco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rob.co/
- group: start
  title: RobCo Studio partner portal
  type: Portal
  url: https://robco.studio/
- group: company
  title: ''
  type: Blog
  url: https://www.rob.co/resources/knowledge/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@robco.de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rob.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rob.co/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/robco/terms/robco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/robco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/robco/privacy/robco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/robco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/robco/eligibility/robco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/robco-eligibility.yml
created: '2026-07-17'
description: RobCo is a Munich- and Austin-based industrial robotics company building software-defined, modular robotic automation delivered as Robotics-as-a-Service (RaaS) with zero upfront capital expenditure. Its modular robot arms (up to 8 axes, 40 kg payload, 2.5 m reach, 0.1 mm repeatability), the Alfie autonomous robot, the RobFlow no-code programming platform, RobCo Studio configuration and simulation tooling, and the RobVision AI vision system let manufacturers automate machine tending, palletizing, materials handling, and finishing tasks. RobCo serves manufacturing, food and beverage, logistics, automotive, wood, and defense customers, and is backed by Lightspeed, Sequoia Capital, Lingotto, Kindred Capital, and Promus Ventures.
image: https://www.rob.co/favicon.ico
layout: provider
modified: '2026-07-21'
name: Robco
nav: Providers
network: true
overview: 'Robco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Industrial Automation, Robotics as a Service, and Manufacturing.


  Robco''s developer surface includes developer portal, engineering blog, support, and 7 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/robco/robco-2026-09-02T154005.png
security:
- kind: domain-security
  name: Robco Domain Security
  slug: robco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robco
tags:
- Company
- Robotics
- Industrial Automation
- Robotics as a Service
- Manufacturing
- No-Code
- Computer Vision
- Physical AI
- Automation
website: https://www.rob.co/
---
