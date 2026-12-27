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
  href: https://artifacts.apis.io/nexa3d/security/nexa3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexa3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexa3d.com
coverage:
  checked: '2026-08-04'
  detail: Nexa3D sold its IP, inventory and equipment to Stratasys in July 2025 and stopped operating; nexa3d.com now 301-redirects off-brand to the am-material-marketplace / iAM Marketplace storefront, its docs/api/developer subdomains no longer resolve in DNS, and its GitHub organization has zero public repositories, so there is no API surface left to profile.
  evidence:
  - status: 301
    url: https://nexa3d.com/
  - status: 404
    url: https://nexa3d.com/openapi.json
  - status: 404
    url: https://nexa3d.com/llms.txt
  - status: 404
    url: https://nexa3d.com/.well-known/agent-card.json
  - status: 404
    url: https://nexa3d.com/.well-known/agent.json
  - status: 404
    url: https://nexa3d.com/.well-known/security.txt
  - status: 301
    url: https://www.am-material-marketplace.com/
  - status: 200
    url: https://github.com/nexa3d
  reason: defunct
  state: none
created: '2026-08-04'
description: 'Nexa3D was a Ventura, California additive-manufacturing company that built ultrafast photopolymer 3D printers (NXE 400, XiP, XiP Pro) around its Lubricant Sublayer Photo-curing (LSPc) process, QLS selective-laser-sintering systems, and the NexaX print-preparation and print-management software. The company disclosed severe funding challenges in late 2024, withdrew from Formnext, scaled back operations, and in July 2025 sold select assets — intellectual property, inventory and equipment, but not personnel — to Stratasys, with customer support and materials continuity moving to Stratasys subsidiary iSQUARED. Nexa3D no longer operates as an independent company: nexa3d.com now 301-redirects to a third-party additive-manufacturing materials marketplace, and no public developer portal, API reference, or machine-readable specification (OpenAPI, AsyncAPI, GraphQL SDL, MCP manifest, agent card) was found on any Nexa3D host, live or archived.'
layout: provider
modified: '2026-09-15'
name: Nexa3D
nav: Providers
network: true
overview: Nexa3D is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Printing, Manufacturing, Hardware, and Industrial.
random_paper: 19
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nexa3d/nexa3d-2026-10-11T111547.png
security:
- kind: domain-security
  name: Nexa3D Domain Security
  slug: nexa3d-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nexa3d
tags:
- Company
- 3D Printing
- Manufacturing
- Hardware
- Industrial
- Defunct
website: https://nexa3d.com
---
