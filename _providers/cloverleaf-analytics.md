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
api_count: 1
apis:
- description: Cloverleaf Analytics platform provides autonomous analytics for insurance, offering monitoring, investigation, and reporting via a conversational interface.
  name: Cloverleaf Platform API
  slug: cloverleaf-platform-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cloverleaf-analytics/llms/cloverleaf-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloverleaf-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/cloverleaf-analytics/hosts/cloverleaf-analytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloverleaf-analytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloverleaf-analytics/vendors/cloverleaf-analytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloverleaf-analytics-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.cloverleafanalytics.com/leadership
- group: auth
  href: https://artifacts.apis.io/cloverleaf-analytics/security/cloverleaf-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloverleaf-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloverleafanalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cloverleafanalytics.com/platform
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloverleafanalytics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloverleafanalytics.com/terms-of-service
- group: operate
  title: ''
  type: Contact
  url: https://www.cloverleafanalytics.com/contact
- group: operate
  title: ''
  type: Support
  url: https://www.cloverleafanalytics.com/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.cloverleafanalytics.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Cloverleaf Analytics delivers an autonomous insurance analytics platform that continuously monitors certified metrics, surfaces critical insights, and investigates drivers with supporting evidence. Their AI‑native solution helps property & casualty insurers reduce surprises, protect performance, and achieve profitable growth via real‑time dashboards, conversational reporting, and predictive analytics.
image: https://cloverleafanalytics.com/og-image.jpg
layout: provider
modified: '2026-11-15'
name: Cloverleaf Analytics
nav: Providers
network: true
overview: 'Cloverleaf Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Analytics, Artificial Intelligence, and Platform.


  Cloverleaf Analytics'' developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cloverleaf Analytics Domain Security
  slug: cloverleaf-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloverleaf-analytics
tags:
- Company
- Insurance
- Analytics
- Artificial Intelligence
- Platform
website: https://www.cloverleafanalytics.com/
---
