---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  href: https://artifacts.apis.io/intenseye/plans/intenseye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intenseye-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/intenseye/security/intenseye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intenseye-domain-security.yml
- group: design
  href: https://artifacts.apis.io/intenseye/conformance/intenseye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intenseye-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.intenseye.com/deployments-and-privacy/privacy-and-security
- group: company
  title: ''
  type: Website
  url: https://www.intenseye.com/
- group: company
  title: ''
  type: Blog
  url: https://www.intenseye.com/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intenseye.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://auth.intenseye.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.intenseye.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intenseye
- group: other
  href: https://artifacts.apis.io/intenseye/compliance/intenseye-compliance.yml
  title: ''
  type: Attestations
  url: compliance/intenseye-compliance.yml
created: '2026-07-17'
description: Intenseye is an AI-powered workplace safety platform that applies computer vision to a facility's existing CCTV cameras to detect unsafe conditions and behaviors in real time and prevent Serious Injuries and Fatalities (SIF). Its Environment, Health and Safety (EHS) product surfaces hazards, compliance gaps, and operational risks across manufacturing, logistics, food & beverage, and other high-risk industries, and can trigger Hard Stop emergency alerts. Intenseye offers cloud, private cloud, and on-premise deployment, is SOC 2 / AICPA certified and GDPR-aligned, uses AES-256 encryption at rest and TLS in transit, and does not use facial recognition. Backed by Insight Partners, Lightspeed Venture Partners, and Point Nine. Intenseye publishes no public API, SDK, or developer portal; product access is through its dashboard and login. It maintains a public GitHub organization of mostly open-source forks and workshops rather than first-party client libraries.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intenseye.png
layout: provider
modified: '2026-07-19'
name: Intenseye
nav: Providers
network: true
overview: 'Intenseye is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workplace Safety, Computer Vision, Artificial Intelligence, and EHS.


  Intenseye''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Intenseye Plans Pricing
  plan_count: 0
  slug: intenseye-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intenseye/intenseye-2026-07-25T222705.png
security:
- kind: domain-security
  name: Intenseye Domain Security
  slug: intenseye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intenseye
tags:
- Company
- Workplace Safety
- Computer Vision
- Artificial Intelligence
- EHS
- Occupational Safety
- Manufacturing
- Industrial IoT
website: https://www.intenseye.com/
---
