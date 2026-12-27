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
    openapi_examples: documented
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
  score: 1.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for CropConex platform, providing endpoints for commodity management, inventory, contracts, and logistics.
  name: CropConex API
  slug: cropconex-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cropconex/hosts/cropconex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cropconex-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cropconex.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CropConex
- group: auth
  href: https://artifacts.apis.io/cropconex/security/cropconex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cropconex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cropconex.com/
- group: company
  title: ''
  type: Blog
  url: https://cropconex.com/blog/
- group: other
  title: ''
  type: Features
  url: https://cropconex.com/features/
- group: start
  title: ''
  type: Demos
  url: https://cropconex.com/demos/
- group: other
  href: https://artifacts.apis.io/cropconex/privacy/cropconex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cropconex-privacy-policy.yml
coverage:
  checked: '2026-10-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at known hosts.
  evidence:
  - status: failed
    url: https://api.cropconex.com/openapi.json
  - status: 404
    url: https://cropconex.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: CropConex provides a specialized commodity management software platform that serves as the operating system for global agricultural supply chains. It streamlines trading and logistics operations by unifying inventory, contracts, orders, and payments in a shared workspace. Users can source products, create contracts, coordinate logistics, and manage payments with real‑time visibility, reducing manual work and errors. The platform offers features such as inventory tracking, contract management, compliance tools, and collaborative workspaces for internal teams and external partners, aiming to improve efficiency and decision‑making across the ag supply chain.
layout: provider
modified: '2026-10-12'
name: CropConex
nav: Providers
network: true
overview: 'CropConex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Supply Chain, Commodity Management, Software-as-a-Service, and Platform.


  CropConex''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 4.8
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cropconex/cropconex-2026-11-03T125638.png
security:
- kind: domain-security
  name: CropConex Domain Security
  slug: cropconex-domain-security
  summary_line: TLSv1.3
slug: cropconex
tags:
- Agriculture
- Supply Chain
- Commodity Management
- Software-as-a-Service
- Platform
website: https://cropconex.com/
---
