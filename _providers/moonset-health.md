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
- group: agent
  href: https://artifacts.apis.io/moonset-health/llms/moonset-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonset-health-llms.txt
- group: other
  href: https://artifacts.apis.io/moonset-health/hosts/moonset-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/moonset-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonset-health/vendors/moonset-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/moonset-health-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.moonsethealth.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moonsethealth.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.moonsethealth.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.moonsethealth.com/blog
- group: auth
  href: https://artifacts.apis.io/moonset-health/security/moonset-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonset-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moonsethealth.com/
coverage:
  checked: '2026-12-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the API host, and no documentation host is identified.
  evidence:
  - status: 404
    url: https://api.moonsethealth.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Moonset Health provides an AI-powered documentation platform for home health and hospice agencies, automating visit documentation across devices. Their solution integrates with major EHR systems such as PointClickCare, MatrixCare, Homecare, Homebase, Netsmart, WellSky, and Axxess, aiming to reduce charting time and improve compliance. The platform offers tools for intake, scribing, compliance, and post‑acute care, delivering significant clinician time savings and operational efficiency.
image: https://www.moonsethealth.com/moonset-social-card.png
layout: provider
modified: '2026-12-22'
name: Moonset Health
nav: Providers
network: true
overview: 'Moonset Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Artificial Intelligence, Documentation, Home Care, and Hospice.


  Moonset Health''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 8.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moonset Health Domain Security
  slug: moonset-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moonset-health
tags:
- Healthcare
- Artificial Intelligence
- Documentation
- Home Care
- Hospice
- EHR Integration
website: https://www.moonsethealth.com/
---
