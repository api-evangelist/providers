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
- description: Healthmap Solutions provides API endpoints for kidney health management data and patient monitoring.
  name: Healthmap Solutions API
  slug: healthmap-solutions-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/healthmap-solutions/hosts/healthmap-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthmap-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthmap-solutions/vendors/healthmap-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthmap-solutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthmapsolutions.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthmapsolutions.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.healthmapsolutions.com/about/leadership
- group: auth
  href: https://artifacts.apis.io/healthmap-solutions/security/healthmap-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthmap-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthmapsolutions.com
coverage:
  checked: '2026-12-03'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.healthmapsolutions.com/about-healthmap
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-03'
description: Healthmap Solutions provides a digital platform focused on improving kidney health management. Their services include patient monitoring, data analytics, and personalized care plans to help individuals manage chronic kidney disease more effectively. The company aims to empower patients and clinicians with actionable insights and streamlined workflows, leveraging modern web technologies and secure data handling practices.
image: https://cdn.prod.website-files.com/6aa457b468efb6d8de533674/6aceb2d5a7f2890053a8b4f6_healthmap-home-og.png
layout: provider
modified: '2026-12-03'
name: Healthmap Solutions
nav: Providers
network: true
overview: Healthmap Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Population Health, Kidney Care, Cardiac Care, Health Plans, and Care Navigation.
random_paper: 1
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthmap-solutions/healthmap-solutions-2026-12-08T214050.png
security:
- kind: domain-security
  name: Healthmap Solutions Domain Security
  slug: healthmap-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: healthmap-solutions
tags:
- Population Health
- Kidney Care
- Cardiac Care
- Health Plans
- Care Navigation
- Predictive Analytics
website: https://www.healthmapsolutions.com
---
