---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/renderlet/hosts/renderlet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/renderlet-hosts.yml
- group: build
  href: https://artifacts.apis.io/renderlet/integrations/renderlet-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/renderlet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/renderlet/vendors/renderlet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/renderlet-vendors.yml
- group: build
  href: https://artifacts.apis.io/renderlet/packages/renderlet-packages.yml
  title: ''
  type: SDKs
  url: packages/renderlet-packages.yml
- group: build
  href: https://artifacts.apis.io/renderlet/packages/renderlet-packages.yml
  title: ''
  type: Packages
  url: packages/renderlet-packages.yml
- group: auth
  href: https://artifacts.apis.io/renderlet/security/renderlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renderlet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.renderlet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rlt-playground.azureedge.net/site/
- group: start
  title: ''
  type: GettingStarted
  url: https://rlt-playground.azureedge.net/site/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/renderlet
created: '2026-12-23'
description: Renderlet, Inc. (renderlet) is a Y Combinator-backed company building intelligent procedural design tools for real-time 3D visualization. Its renderlet compiler (rlc) turns a declarative YAML renderspec into a self-contained WebAssembly binary (a renderlet), and its open-source wander SDK (MIT, C++) hosts and renders those renderlets inside games and apps across Direct3D, OpenGL and the web. It publishes no hosted HTTP API; the compiler playground is invite-only preview access.
image: https://cdn.prod.website-files.com/65ecaf67253cc0b11bba5085/65f08107f0750d1fded509c3_web-img.png
layout: provider
modified: '2026-12-23'
name: Renderlet
nav: Providers
network: true
overview: 'Renderlet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D, Procedural Generation, WebAssembly, and Graphics.


  Renderlet''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
plans:
- name: Renderlet Plans Pricing
  plan_count: 0
  slug: renderlet-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Renderlet Rate Limits
  slug: renderlet-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 4.8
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
  name: Renderlet Domain Security
  slug: renderlet-domain-security
  summary_line: TLSv1.3 · HSTS
slug: renderlet
tags:
- Company
- 3D
- Procedural Generation
- WebAssembly
- Graphics
- Rendering
- SDK
- Open Source
website: https://www.renderlet.com/
---
