---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal for Capango offering API documentation and integration guides.
  name: Capango Developer Portal
  slug: capango-developer-portal
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/capango/plans/capango-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/capango-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/capango/llms/capango-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capango-llms.txt
- group: auth
  href: https://artifacts.apis.io/capango/well-known/capango-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/capango-help-security.txt
- group: agent
  href: https://artifacts.apis.io/capango/well-known/capango-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/capango-well-known.yml
- group: other
  href: https://artifacts.apis.io/capango/hosts/capango-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capango-hosts.yml
- group: other
  href: https://artifacts.apis.io/capango/vendors/capango-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capango-vendors.yml
- group: operate
  title: ''
  type: Support
  url: http://help.capango.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capango.com/privacy.html
- group: docs
  title: ''
  type: Documentation
  url: https://dev.capango.com/
- group: auth
  href: https://artifacts.apis.io/capango/security/capango-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capango-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capango.com/
- group: other
  href: https://artifacts.apis.io/capango/privacy/capango-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capango-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: Documentation is public but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.capango.com/
  - status: 200
    url: http://help.capango.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Capango provides a hiring suite for the service economy, offering employer portals, seeker mobile apps, a job board, and a Job Launchpad for first‑time workers. It connects employers and hourly workers in retail, restaurants, and hospitality, enabling posting, screening, interviewing, and hiring through a unified platform available in English, Spanish, and French.
image: https://www.capango.com/og-image.png
layout: provider
modified: '2026-10-06'
name: Capango
nav: Providers
network: true
overview: 'Capango is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Workforce, Software-as-a-Service, and Service Economy.


  Capango''s developer surface includes support, documentation, and 10 more developer resources.'
plans:
- name: Capango Plans Pricing
  plan_count: 3
  slug: capango-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 19.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 18.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capango/capango-2026-11-03T123155.png
security:
- kind: domain-security
  name: Capango Domain Security
  slug: capango-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capango
tags:
- Company
- Hiring
- Workforce
- Software-as-a-Service
- Service Economy
website: https://capango.com/
---
