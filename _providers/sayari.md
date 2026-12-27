---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sayari.com
  baseurl_source: declared
  description: Sayari API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Sayari API
  slug: sayari-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/sayari/rate-limits/sayari-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sayari-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sayari/rules/sayari-rules.yml
  title: ''
  type: Spectral
  url: rules/sayari-rules.yml
- group: design
  href: https://artifacts.apis.io/sayari/json-ld/sayari-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sayari-context.jsonld
- group: design
  href: https://artifacts.apis.io/sayari/vocabulary/sayari-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sayari-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sayari/data-model/sayari-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sayari-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sayari/changelog/sayari-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sayari-changelog.yml
- group: design
  href: https://artifacts.apis.io/sayari/conventions/sayari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sayari-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sayari/authentication/sayari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sayari-authentication.yml
- group: operate
  href: https://artifacts.apis.io/sayari/lifecycle/sayari-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sayari-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sayari/lifecycle/sayari-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sayari-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sayari/conformance/sayari-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sayari-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sayari/llms/sayari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sayari-llms.txt
- group: build
  href: https://artifacts.apis.io/sayari/mcp/sayari-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sayari-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sayari/mcp/sayari-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sayari-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sayari/well-known/sayari-documentation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sayari-documentation-security.txt
- group: agent
  href: https://artifacts.apis.io/sayari/well-known/sayari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sayari-well-known.yml
- group: other
  href: https://artifacts.apis.io/sayari/hosts/sayari-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sayari-hosts.yml
- group: other
  href: https://artifacts.apis.io/sayari/vendors/sayari-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sayari-vendors.yml
- group: build
  href: https://artifacts.apis.io/sayari/packages/sayari-packages.yml
  title: ''
  type: SDKs
  url: packages/sayari-packages.yml
- group: build
  href: https://artifacts.apis.io/sayari/packages/sayari-packages.yml
  title: ''
  type: Packages
  url: packages/sayari-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sayari.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sayari.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://sayari.com/resources/newsroom
- group: company
  title: ''
  type: Blog
  url: https://sayari.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.sayari.com/api/guides/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sayari.com/
- group: docs
  title: ''
  type: APIReference
  url: https://documentation.sayari.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/sayari/security/sayari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sayari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sayari.com/
coverage:
  checked: '2026-12-21'
  detail: API documentation requires a request for access and does not provide a public OpenAPI spec.
  evidence:
  - status: 200
    url: https://sayari.com/platform/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sayari provides sovereign AI‑driven risk intelligence, mapping the global shadow economy with billions of records across hundreds of jurisdictions. Their platform offers AI‑enhanced due‑diligence, sanctions screening, beneficial‑ownership tracing, and supply‑chain risk analysis for enterprises and governments.
image: https://sayari.com/wp-content/uploads/2026/08/sayari-risk-management-AI-solution-open-graph.png
json_schemas:
- name: GetV1ResolutionResponse
  property_count: 3
  slug: sayari-get-v1-resolution-response
- name: PostV1AttributeResponse
  property_count: 1
  slug: sayari-post-v1-attribute-response
jsonld:
- class_count: 2
  name: Sayari Context
  property_count: 0
  slug: sayari-context
layout: provider
mcp_servers:
- description: Remote MCP server at documentation.sayari.com.
  name: Sayari MCP Server
  slug: sayari-mcp-yml
modified: '2026-12-21'
name: Sayari
nav: Providers
network: true
overview: 'Sayari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Risk Intelligence, Compliance, Sanctions Screening, Beneficial Ownership, and Trade Compliance.


  The Sayari catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sayari''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, API reference, and 23 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 2
  name: Sayari Rate Limits
  slug: sayari-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Sayari API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: sayari-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 36.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.39
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 48.8
    discoverability: 86.7
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sayari Authentication
  slug: sayari-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sayari Domain Security
  slug: sayari-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: sayari
tags:
- Risk Intelligence
- Compliance
- Sanctions Screening
- Beneficial Ownership
- Trade Compliance
- Economic Security
- Artificial Intelligence
- Third-Party Risk Management
website: https://sayari.com/
---
