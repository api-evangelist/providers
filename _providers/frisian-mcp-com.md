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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Frisian MCP API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Frisian MCP API
  slug: frisian-mcp-com-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/frisian-mcp-com/rules/frisian-mcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/frisian-mcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/frisian-mcp-com/vocabulary/frisian-mcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frisian-mcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frisian-mcp-com/conformance/frisian-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frisian-mcp-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/frisian-mcp-com/hosts/frisian-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frisian-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/frisian-mcp-com/vendors/frisian-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frisian-mcp-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/frisian-mcp-com/packages/frisian-mcp-com-packages.yml
  title: ''
  type: SDKs
  url: packages/frisian-mcp-com-packages.yml
- group: build
  href: https://artifacts.apis.io/frisian-mcp-com/packages/frisian-mcp-com-packages.yml
  title: ''
  type: Packages
  url: packages/frisian-mcp-com-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://frisian-mcp.com/tech/changelog
- group: auth
  href: https://artifacts.apis.io/frisian-mcp-com/security/frisian-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frisian-mcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frisian-mcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://frisian-mcp.com/docs/python/v1.1/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://frisian-mcp.com/docs/python/v1.1/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://frisian-mcp.com/docs/python/v1.1/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Frisian-MCP
coverage:
  checked: '2026-11-08'
  detail: Provider documentation pages are public HTML but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://frisian-mcp.com/docs/python/v1.1/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Frisian MCP provides a context‑aware MCP (Multi‑Component Platform) solution that solves token bloat on the server side. It offers progressive discovery, paginated reads, and lean write responses, turning existing REST APIs into efficient MCP servers without excessive token overhead. The platform includes SDKs for Python and NPM, and is live on PyPI and npm for developers.
image: https://frisian-mcp.com/frisian_flag.png
layout: provider
modified: '2026-11-08'
name: Frisian MCP
nav: Providers
network: true
overview: 'Frisian MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP, Context-Aware, Token Bloat, and SDK.


  The Frisian MCP catalog on APIs.io includes 1 Spectral governance ruleset.


  Frisian MCP''s developer surface includes changelog, documentation, API reference, getting-started guide, and 10 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Frisian MCP API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: frisian-mcp-com-rules
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 19.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 34.9
    discoverability: 48.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frisian-mcp-com/frisian-mcp-com-2026-12-08T210852.png
security:
- kind: domain-security
  name: Frisian MCP Domain Security
  slug: frisian-mcp-com-domain-security
  summary_line: TLSv1.3
slug: frisian-mcp-com
tags:
- MCP
- Context-Aware
- Token Bloat
- SDK
website: https://frisian-mcp.com/
---
