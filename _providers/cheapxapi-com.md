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
- group: other
  href: https://artifacts.apis.io/cheapxapi-com/hosts/cheapxapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cheapxapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cheapxapi-com/vendors/cheapxapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cheapxapi-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cheapxapi-com/security/cheapxapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cheapxapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cheapxapi.com/
coverage:
  checked: '2026-12-23'
  detail: cheapxapi.com, www.cheapxapi.com and the registry-advertised MCP endpoint api.cheapxapi.com/mcp all return HTTP 410 Gone with the message "Service permanently discontinued."
  evidence:
  - status: 410
    url: https://cheapxapi.com/
  - status: 410
    url: https://api.cheapxapi.com/
  - status: 410
    url: https://api.cheapxapi.com/mcp
  reason: defunct
  state: none
created: '2026-12-23'
description: 'cheapxapi (cheapxapi.com) is a defunct API service that was listed in the MCP registry as com.cheapxapi/mcp with a remote MCP endpoint at https://api.cheapxapi.com/mcp. As of 2026-12-23 every host answers HTTP 410 Gone: the website says "410 Gone — Service permanently discontinued. Support: support@cheapxapi.com" and the API host returns {"status":"gone","code":410,"message":"Service permanently discontinued."}. No documentation, contract or agent surface remains.'
layout: provider
modified: '2026-12-23'
name: cheapxapi
nav: Providers
network: true
overview: cheapxapi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, MCP, API Service, and Discontinued.
random_paper: 31
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: cheapxapi Domain Security
  slug: cheapxapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cheapxapi-com
tags:
- Company
- Defunct
- MCP
- API Service
- Discontinued
website: https://cheapxapi.com/
---
