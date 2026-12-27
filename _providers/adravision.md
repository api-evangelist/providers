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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Adravision provides a shared intelligence platform for dental practices, payers, and patients.
  name: Adravision API
  slug: adravision-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/adravision/llms/adravision-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adravision-llms.txt
- group: agent
  href: https://artifacts.apis.io/adravision/well-known/adravision-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adravision-well-known.yml
- group: other
  href: https://artifacts.apis.io/adravision/hosts/adravision-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adravision-hosts.yml
- group: other
  href: https://artifacts.apis.io/adravision/vendors/adravision-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adravision-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adra.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/adravision/security/adravision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adravision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.adra.ai
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on documented hosts.
  evidence:
  - status: 404
    url: https://api.adra.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Adravision provides a shared intelligence platform for dental practices, payers, and patients, transforming fragmented clinical and operational data into structured insights. Their solution automates documentation, supports claim review, and delivers patient‑focused communication, improving workflow efficiency and care outcomes across the dental ecosystem.
image: https://static.wixstatic.com/media/bf2efe_c847549f2ba341d4a6b96675b5629a51%7Emv2.png/v1/fit/w_2500,h_1330,al_c/bf2efe_c847549f2ba341d4a6b96675b5629a51%7Emv2.png
layout: provider
modified: '2026-12-06'
name: Adravision
nav: Providers
network: true
overview: Adravision is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dental, Healthcare, Artificial Intelligence, and Documentation.
random_paper: 32
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adravision/adravision-2026-12-08T091219.png
security:
- kind: domain-security
  name: Adravision Domain Security
  slug: adravision-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adravision
tags:
- Company
- Dental
- Healthcare
- Artificial Intelligence
- Documentation
website: https://www.adra.ai
---
