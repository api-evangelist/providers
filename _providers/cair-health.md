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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Cair Health platform
  name: Cair Health API
  slug: cair-health-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cair-health/llms/cair-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cair-health-llms.txt
- group: other
  href: https://artifacts.apis.io/cair-health/a2a/cair-health-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/cair-health-a2a.yml
- group: agent
  href: https://artifacts.apis.io/cair-health/well-known/cair-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cair-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/cair-health/hosts/cair-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cair-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/cair-health/vendors/cair-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cair-health-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cairhealth.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cairhealth.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cairhealth.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cairhealth.com/template-info/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.cairhealth.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cairhealth.com/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/cair-health/security/cair-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cair-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cairhealth.com/
coverage:
  checked: '2026-12-13'
  detail: Home page renders via JavaScript and provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.cairhealth.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Cair Health uses AI to streamline medical insurance claim processing, offering automated claim submission, denial follow‑up, coding assistance, and payer phone support. Their platform aims to simplify insurance workflows one claim at a time, targeting providers and payers seeking faster, error‑reduced operations.
layout: provider
modified: '2026-12-13'
name: Cair Health
nav: Providers
network: true
overview: 'Cair Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Artificial Intelligence, Insurance, and Claims.


  Cair Health''s developer surface includes pricing, documentation, changelog, engineering blog, API reference, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 16.6
      score: 5.5
      weight: 0.15
    base: 15.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cair Health Domain Security
  slug: cair-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cair-health
tags:
- Company
- Health
- Artificial Intelligence
- Insurance
- Claims
- Automation
website: https://www.cairhealth.com/
---
