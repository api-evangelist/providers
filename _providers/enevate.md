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
  href: https://artifacts.apis.io/enevate/security/enevate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enevate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enevate.com/
coverage:
  checked: '2026-08-12'
  detail: enevate.com 302s to a "Website Temporarily Unavailable" notice saying the prior Enevate Corporation website has been retired and the domain is under new ownership after an asset acquisition, and the host now answers 200 with that same 11,883-byte placeholder for every path including /openapi.json and /llms.txt.
  evidence:
  - status: 302
    url: https://www.enevate.com/
  - status: 200
    url: https://www.enevate.com/index.html
  - status: 200
    url: https://www.enevate.com/openapi.json
  - status: 404
    url: https://www.enevate.com/.well-known/agent-card.json
  - status: 404
    url: https://www.enevate.com/.well-known/security.txt
  - status: 404
    url: https://github.com/enevate
  reason: defunct
  state: none
created: '2026-08-12'
description: 'Enevate Corporation was an Irvine, California battery technology company that developed and licensed silicon-dominant lithium-ion anode and cell technology — marketed as HD-Energy and XFC-Energy — aimed at extreme fast charging (roughly five minutes to a substantial state of charge), high energy density, and cold-weather performance for electric vehicles, with a licensing rather than cell-manufacturing business model. It was a materials and cell-chemistry licensor, not a software vendor, and it never operated a developer program, public API, SDK or webhook surface. As of an August 2026 probe the company''s own domain no longer serves a company website: enevate.com redirects to a "Website Temporarily Unavailable" domain notice stating the prior Enevate Corporation website has been retired and the domain is now under new ownership following an asset acquisition process, and that all previously published statements about products, services, partnerships and company operations
  should no longer be considered current. This profile is retained as a recorded absence with the probe evidence attached.'
layout: provider
modified: '2026-09-15'
name: Enevate
nav: Providers
network: true
overview: Enevate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Technology, Lithium-Ion, Electric Vehicles, and Energy Storage.
random_paper: 24
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enevate/enevate-2026-09-02T145400.png
security:
- kind: domain-security
  name: Enevate Domain Security
  slug: enevate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enevate
tags:
- Company
- Battery Technology
- Lithium-Ion
- Electric Vehicles
- Energy Storage
- Advanced Materials
- Technology Licensing
- Defunct
website: https://www.enevate.com/
---
