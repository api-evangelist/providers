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
    event_surface_described: documented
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Itcons.app platform, providing endpoints for field work management integration.
  name: Itcons.app API
  slug: api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/itcons-app/overlays/itcons-app-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/itcons-app-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/itcons-app/llms/itcons-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itcons-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/itcons-app/well-known/itcons-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itcons-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/itcons-app/hosts/itcons-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itcons-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/itcons-app/vendors/itcons-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itcons-app-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://itcons.app/Webhooks
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.itcons.app/
- group: auth
  href: https://artifacts.apis.io/itcons-app/security/itcons-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itcons-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itcons.app/
- group: docs
  title: ''
  type: Documentation
  url: https://itcons.app/producto
- group: company
  title: ''
  type: Blog
  url: https://itcons.app/blog/
coverage:
  checked: '2026-11-13'
  detail: Only a minimal discovery OpenAPI spec without paths was found at https://itcons.app/.well-known/openapi.json.
  evidence:
  - status: 200
    url: https://itcons.app/.well-known/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Itcons.app provides a digital platform for field work management, enabling companies to create, edit, and track work reports, maintenance checklists, expense sheets, and attendance records. The solution supports multiple sectors such as construction, municipal services, logistics, and gardening, offering modules for work orders, digital delivery notes, and vacation management. With over 50,000 downloads, the app is available on Android and iOS, and integrates with APIs for automation and MCP services.
image: https://itcons.app/wp-content/uploads/2022/07/App_ordenes_de_trabajo_partes_de_trabajo_android_-ios393.webp
layout: provider
modified: '2026-11-12'
name: Itcons.app
nav: Providers
network: true
overview: 'Itcons.app is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Field Work, Digital Platform, Construction, Municipal Services, and Logistics.


  Itcons.app''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 11.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/itcons-app/itcons-app-2026-12-08T221416.png
security:
- kind: domain-security
  name: Itcons.app Domain Security
  slug: itcons-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: itcons-app
tags:
- Field Work
- Digital Platform
- Construction
- Municipal Services
- Logistics
- Gardening
website: https://itcons.app/
---
