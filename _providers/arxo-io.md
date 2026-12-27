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
  - authentication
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 25.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Reference documentation for the Arxo Law platform.
  name: Arxo Law
  slug: arxo-law
- description: 'arxo-io API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: arxo-io API
  slug: arxo-io-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/arxo-io/mcp/arxo-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/arxo-io-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/arxo-io/rules/arxo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/arxo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/arxo-io/json-ld/arxo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arxo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/arxo-io/vocabulary/arxo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arxo-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arxo-io/data-model/arxo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arxo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/arxo-io/errors/arxo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arxo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arxo-io/conformance/arxo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arxo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arxo-io/llms/arxo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arxo-io-llms.txt
- group: other
  href: https://artifacts.apis.io/arxo-io/hosts/arxo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arxo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/arxo-io/vendors/arxo-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arxo-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/arxo-io/packages/arxo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/arxo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/arxo-io/packages/arxo-io-packages.yml
  title: ''
  type: Packages
  url: packages/arxo-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.arxo.io/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arxo.io/guide/quickstart/
- group: auth
  href: https://artifacts.apis.io/arxo-io/security/arxo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arxo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arxo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arxo.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arxo.io/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@arxo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arxohq
coverage:
  checked: '2026-10-29'
  detail: Documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract is provided.
  evidence:
  - status: 200
    url: https://docs.arxo.io/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Arxo provides Law as Code infrastructure, writing statutes and regulations as executable models that run on case facts and return answers with the underlying provisions. The platform enables applications and AI agents to query versioned legal models, see where official text does not apply, and publish findings to a public register after notifying responsible offices.
image: https://www.arxo.io/og.png
json_schemas:
- name: GetApiDeadlineCaptureResponse
  property_count: 11
  slug: arxo-io-get-api-deadline-capture-response
- name: PostApiDeadlineEvaluateRequest
  property_count: 3
  slug: arxo-io-post-api-deadline-evaluate-request
- name: PostApiDeadlineEvaluateResponse
  property_count: 4
  slug: arxo-io-post-api-deadline-evaluate-response
- name: PostApiDeadlineReplayResponse
  property_count: 2
  slug: arxo-io-post-api-deadline-replay-response
- name: PostMcpRequest
  property_count: 4
  slug: arxo-io-post-mcp-request
- name: PostMcpResponse
  property_count: 5
  slug: arxo-io-post-mcp-response
jsonld:
- class_count: 7
  name: Arxo Io Context
  property_count: 27
  slug: arxo-io-context
layout: provider
modified: '2026-10-29'
name: arxo-io
nav: Providers
network: true
overview: 'arxo-io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Law Tech, Legal Tech, RegTech, and Artificial Intelligence.


  The arxo-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  arxo-io''s developer surface includes API reference, getting-started guide, documentation, engineering blog, and 16 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: arxo-io API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: arxo-io-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 18.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 19.7
    contract_quality: 26.1
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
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
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arxo-io/arxo-io-2026-11-03T121146.png
security:
- kind: authentication
  name: arxo-io Authentication
  slug: arxo-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: arxo-io Domain Security
  slug: arxo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arxo-io
tags:
- Company
- Law Tech
- Legal Tech
- RegTech
- Artificial Intelligence
website: https://arxo.io/
---
