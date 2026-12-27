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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP Rating provides a meta‑server gateway to discover and connect to MCP servers via a single endpoint.
  name: MCP Rating API
  slug: mcp-rating-api
- description: 'mcprating-io API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: mcprating-io API
  slug: mcprating-io-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/mcprating-io/rules/mcprating-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mcprating-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mcprating-io/vocabulary/mcprating-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mcprating-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mcprating-io/conformance/mcprating-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcprating-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcprating-io/mcp/mcprating-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcprating-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/mcprating-io/hosts/mcprating-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcprating-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcprating-io/vendors/mcprating-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcprating-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/mcprating-io/packages/mcprating-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mcprating-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mcprating-io/packages/mcprating-io-packages.yml
  title: ''
  type: Packages
  url: packages/mcprating-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://mcprating.io/category/security
- group: auth
  href: https://artifacts.apis.io/mcprating-io/security/mcprating-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcprating-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcprating.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mcprating.io/docs
- group: start
  title: ''
  type: Quickstart
  url: https://mcprating.io/quickstart
- group: company
  title: ''
  type: Blog
  url: https://mcprating.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcprating.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcprating.io/privacy
- group: commercial
  href: https://artifacts.apis.io/mcprating-io/terms/mcprating-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mcprating-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mcprating-io/privacy/mcprating-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcprating-io-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/mcprating-io/ai-preferences/mcprating-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mcprating-io-ai-preferences.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://mcprating.io/docs/overview
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: MCP Rating is a platform that discovers, scores, and runs MCP servers safely. It provides a searchable catalog of over 86,000 MCP servers across categories such as developer tools, finance, AI, and more. Users can browse servers, view quality signals, and connect to them via the MCP Gateway with built-in security and compliance checks. The service offers quickstart guides, documentation, and a blog to help developers integrate MCP servers into their workflows.
layout: provider
mcp_servers:
- description: Remote MCP server at mcprating.io.
  name: mcprating-io MCP Server
  slug: mcprating-io-mcp-yml
modified: '2026-10-30'
name: mcprating-io
nav: Providers
network: true
overview: 'mcprating-io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Platform, Catalog, and Security.


  The mcprating-io catalog on APIs.io includes 1 Spectral governance ruleset.


  mcprating-io''s developer surface includes documentation, quickstart, engineering blog, and 16 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: mcprating-io API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: mcprating-io-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 30.2
    discoverability: 56.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcprating-io/mcprating-io-2026-11-03T135414.png
security:
- kind: domain-security
  name: mcprating-io Domain Security
  slug: mcprating-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mcprating-io
tags:
- Company
- MCP
- Platform
- Catalog
- Security
website: https://mcprating.io/
---
