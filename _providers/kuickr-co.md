---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Kuickr API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-14); not the provider''s own document.'
  name: Kuickr API
  slug: kuickr-co-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/kuickr-co/rules/kuickr-co-rules.yml
  title: ''
  type: Spectral
  url: rules/kuickr-co-rules.yml
- group: design
  href: https://artifacts.apis.io/kuickr-co/vocabulary/kuickr-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kuickr-co-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/kuickr-co/cli/kuickr-co-cli.yml
  title: ''
  type: CLI
  url: cli/kuickr-co-cli.yml
- group: auth
  href: https://artifacts.apis.io/kuickr-co/authentication/kuickr-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kuickr-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/kuickr-co/conformance/kuickr-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kuickr-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kuickr-co/llms/kuickr-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuickr-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/kuickr-co/mcp/kuickr-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kuickr-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kuickr-co/well-known/kuickr-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kuickr-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/kuickr-co/hosts/kuickr-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kuickr-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/kuickr-co/vendors/kuickr-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kuickr-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kuickr.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kuickr.co/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://kuickr.co/get-started
- group: company
  title: ''
  type: Blog
  url: https://kuickr.co/blog
- group: auth
  href: https://artifacts.apis.io/kuickr-co/security/kuickr-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuickr-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kuickr.co/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found at the API host despite accessible documentation.
  evidence:
  - status: 404
    url: https://api.kuickr.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Kuickr provides a platform where agents can build client reports, menus, order request systems, and games from reusable parts. It keeps these applications live at a single address, handling answers and allowing continuous updates. The service targets developers needing flexible, modular solutions for rapid deployment and iteration, emphasizing live maintenance and easy integration.
image: https://kuickr.co/assets/brand/kuickr-og-cd1c8a24.png
layout: provider
mcp_servers:
- description: Remote MCP server at kuickr.co requiring OAuth.
  name: Kuickr MCP Server
  slug: kuickr-co-mcp-yml
modified: '2026-11-14'
name: Kuickr
nav: Providers
network: true
overview: 'Kuickr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Automation, Low-Code, Developer Tools, and Company.


  The Kuickr catalog on APIs.io includes 1 Spectral governance ruleset.


  Kuickr''s developer surface includes CLI, authentication, getting-started guide, engineering blog, and 12 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Kuickr API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: kuickr-co-rules
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 22.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kuickr-co/kuickr-co-2026-12-08T223546.png
security:
- kind: authentication
  name: Kuickr Authentication
  slug: kuickr-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kuickr Domain Security
  slug: kuickr-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kuickr-co
tags:
- Platform
- Automation
- Low-Code
- Developer Tools
- Company
website: https://kuickr.co/
---
