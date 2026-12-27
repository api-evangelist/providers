---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    markdown_negotiation: true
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
  score: 23.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SVGFarm Agentic Access
  operation_count: 2
  slug: svg-farm-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: OAuth-protected Streamable HTTP MCP endpoint for SVG icon search and retrieval.
  name: SVGFarm MCP
  slug: svgfarm-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/svg-farm/agentic-access/svg-farm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/svg-farm-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/svg-farm/plans/svg-farm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/svg-farm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/svg-farm/rules/svg-farm-rules.yml
  title: ''
  type: Spectral
  url: rules/svg-farm-rules.yml
- group: design
  href: https://artifacts.apis.io/svg-farm/conformance/svg-farm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/svg-farm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/svg-farm/well-known/svg-farm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svg-farm-well-known.yml
- group: other
  href: https://artifacts.apis.io/svg-farm/hosts/svg-farm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svg-farm-hosts.yml
- group: other
  href: https://artifacts.apis.io/svg-farm/vendors/svg-farm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svg-farm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/svg-farm/authentication/svg-farm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/svg-farm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/svg-farm/security/svg-farm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svg-farm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svg.farm/
- group: docs
  title: ''
  type: APIReference
  url: https://svg.farm/icons
- group: start
  title: ''
  type: GettingStarted
  url: https://svg.farm/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svg.farm/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svg.farm/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://svg.farm/.well-known/openapi.json
  - status: 401
    url: https://svg.farm/mcp
  - status: 200
    url: https://svg.farm/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: SVGFarm provides a free, searchable library of SVG icons for browsers and MCP clients. Users can explore, copy, and integrate icons into applications, with support for popular icon packs and licensing compliance. The service offers unlimited access, team collaboration features, and optional paid plans for enhanced capabilities.
image: https://svg.farm/share.png
layout: provider
modified: '2026-11-26'
name: SVGFarm
nav: Providers
network: true
overview: 'SVGFarm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Icons, Free, Search, and Collaboration.


  The SVGFarm catalog on APIs.io includes 1 Spectral governance ruleset.


  SVGFarm''s developer surface includes authentication, API reference, getting-started guide, and 11 more developer resources.'
plans:
- name: SVGFarm Plans Pricing
  plan_count: 3
  slug: svg-farm-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: SVGFarm API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: svg-farm-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SVGFarm Authentication
  slug: svg-farm-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SVGFarm Domain Security
  slug: svg-farm-domain-security
  summary_line: TLSv1.3
slug: svg-farm
tags:
- Company
- Icons
- Free
- Search
- Collaboration
website: https://svg.farm/
---
