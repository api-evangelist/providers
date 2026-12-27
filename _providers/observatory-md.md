---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 3.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Observatory Agentic Access
  operation_count: 1
  slug: observatory-md-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Provides daily download counts, version histories, categories, and tags for every community plugin of the Obsidian note‑taking app.
  name: Observatory API
  slug: observatory-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/observatory-md/agentic-access/observatory-md-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/observatory-md-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/observatory-md/rules/observatory-md-rules.yml
  title: ''
  type: Spectral
  url: rules/observatory-md-rules.yml
- group: agent
  href: https://artifacts.apis.io/observatory-md/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/observatory-md/errors/observatory-md-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/observatory-md-problem-types.yml
- group: design
  href: https://artifacts.apis.io/observatory-md/conformance/observatory-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/observatory-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/observatory-md/llms/observatory-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/observatory-md-llms.txt
- group: other
  href: https://artifacts.apis.io/observatory-md/hosts/observatory-md-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/observatory-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/observatory-md/vendors/observatory-md-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/observatory-md-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://observatory.md/privacy
- group: auth
  href: https://artifacts.apis.io/observatory-md/security/observatory-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observatory-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://observatory.md/
- group: docs
  title: ''
  type: Documentation
  url: https://observatory.md/data
- group: docs
  title: ''
  type: APIReference
  url: https://observatory.md/openapi.json
created: '2026-12-25'
description: Observatory provides daily download counts, version histories, categories, and tags for every community plugin of the Obsidian note‑taking app. All data is public, requires no API key or account, and is regenerated each day. The service is operated by System 3, which also creates the paid Relay plugin for Obsidian. Users can query plugin statistics via simple HTTP endpoints or fetch the OpenAPI specification for programmatic access.
image: https://observatory.md/og/home.png?v=759c8a0a
layout: provider
modified: '2026-12-25'
name: Observatory
nav: Providers
network: true
overview: 'Observatory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Analytics, Obsidian, and Plugins.


  The Observatory catalog on APIs.io includes 1 Spectral governance ruleset.


  Observatory''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Observatory API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: observatory-md-rules
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Observatory Domain Security
  slug: observatory-md-domain-security
  summary_line: TLSv1.3 · HSTS
slug: observatory-md
tags:
- Company
- Data
- Analytics
- Obsidian
- Plugins
website: https://observatory.md/
---
