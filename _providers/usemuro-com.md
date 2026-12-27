---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free MCP server providing paint colour data for AI agents and developers. Offers access to 51,000+ colours across 35 brands via JSON streaming.
  name: Muro MCP
  slug: muro-mcp
- baseURL: https://usemuro.com
  baseurl_source: declared
  description: Muro API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Muro API
  slug: usemuro-com-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/usemuro-com/rules/usemuro-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usemuro-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usemuro-com/vocabulary/usemuro-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usemuro-com-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/usemuro-com/cli/usemuro-com-cli.yml
  title: ''
  type: CLI
  url: cli/usemuro-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/usemuro-com/security/usemuro-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/usemuro-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usemuro-com/authentication/usemuro-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usemuro-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/usemuro-com/conformance/usemuro-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usemuro-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usemuro-com/llms/usemuro-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usemuro-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/usemuro-com/well-known/usemuro-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usemuro-com-security.txt
- group: agent
  href: https://artifacts.apis.io/usemuro-com/well-known/usemuro-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usemuro-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usemuro-com/hosts/usemuro-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usemuro-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usemuro-com/vendors/usemuro-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usemuro-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/usemuro-com/packages/usemuro-com-packages.yml
  title: ''
  type: SDKs
  url: packages/usemuro-com-packages.yml
- group: build
  href: https://artifacts.apis.io/usemuro-com/packages/usemuro-com-packages.yml
  title: ''
  type: Packages
  url: packages/usemuro-com-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usemuro.com/en/developers
- group: company
  title: ''
  type: Blog
  url: https://usemuro.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usemuro.com/start/quickstart/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usemuro.com/
- group: auth
  href: https://artifacts.apis.io/usemuro-com/security/usemuro-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usemuro-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usemuro-com/security/usemuro-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usemuro-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usemuro.com/
coverage:
  checked: '2026-11-27'
  detail: Developer portal provides only MCP streaming endpoint without a public OpenAPI spec.
  evidence:
  - status: 200
    url: https://usemuro.com/en/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Muro provides an AI-powered paint colour visualizer platform that helps users discover, compare, and preview paint colours from major brands on walls and surfaces. The service offers a free MCP server for developers and AI agents to access a catalog of over 51,000 colours, supports colour conversion across brands, and includes tools like paint calculators and colour converters. It targets homeowners, designers, painters, and developers integrating paint data into applications.
image: https://usemuro.com/og-image.jpg
layout: provider
modified: '2026-11-27'
name: Muro
nav: Providers
network: true
overview: 'Muro is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Paint, Visualizer, and Colors.


  The Muro catalog on APIs.io includes 1 Spectral governance ruleset.


  Muro''s developer surface includes CLI, authentication, engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Muro API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: usemuro-com-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 26.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Muro Authentication
  slug: usemuro-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Muro Domain Security
  slug: usemuro-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Muro Vulnerability Disclosure
  slug: usemuro-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usemuro-com
tags:
- Company
- Artificial Intelligence
- Paint
- Visualizer
- Colors
- Developers
website: https://usemuro.com/
---
