---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Developer portal for Avero providing API documentation and resources.
  name: Avero API
  slug: avero-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://averoinc.com/packages/
- group: commercial
  href: https://artifacts.apis.io/avero/plans/avero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avero-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/avero/well-known/avero-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/avero-status-security.txt
- group: agent
  href: https://artifacts.apis.io/avero/well-known/avero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avero-well-known.yml
- group: other
  href: https://artifacts.apis.io/avero/hosts/avero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avero-hosts.yml
- group: other
  href: https://artifacts.apis.io/avero/vendors/avero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avero-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://averoinc.com/legal-notice
- group: operate
  title: ''
  type: StatusPage
  url: http://status.averoinc.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://averoinc.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://login.averoinc.com/r/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://developer.averoinc.com/
- group: auth
  href: https://artifacts.apis.io/avero/security/avero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://averoinc.com
- group: commercial
  href: https://artifacts.apis.io/avero/terms/avero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avero/privacy/avero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avero-privacy-policy.yml
coverage:
  checked: 2026-09-26
  detail: Developer portal returns only a JavaScript SPA shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://developer.averoinc.com/openapi.json
  - status: 404
    url: https://developer.averoinc.com/openapi.yaml
  - status: 200
    url: https://developer.averoinc.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Avero provides a cloud‑based hospitality operations platform that helps restaurant operators, hotel groups, casinos and other food‑service businesses manage staff, inventory, sales and customer engagement. The solution offers real‑time dashboards, mobile logbooks, and analytics to improve efficiency and service quality across multiple locations.
layout: provider
modified: '2026-09-26'
name: Avero
nav: Providers
network: true
overview: 'Avero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Restaurant, Software-as-a-Service, and Analytics.


  Avero''s developer surface includes pricing, documentation, and 13 more developer resources.'
plans:
- name: Avero Plans Pricing
  plan_count: 3
  slug: avero-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 22.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avero/avero-2026-10-11T101155.png
security:
- kind: domain-security
  name: Avero Domain Security
  slug: avero-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avero
tags:
- Hospitality
- Restaurant
- Software-as-a-Service
- Analytics
website: https://averoinc.com
---
