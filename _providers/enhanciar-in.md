---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Enhanciar platform providing AI-powered company brain functionalities.
  name: Enhanciar API
  slug: enhanciar-api
- description: 'Enhanciar API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Enhanciar API
  slug: enhanciar-in-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/enhanciar-in/capabilities/enhanciar-in-capability-edges.yml
  title: Enhanciar Business Capability Map
  type: CapabilityMap
  url: capabilities/enhanciar-in-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/enhanciar-in/plans/enhanciar-in-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enhanciar-in-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/enhanciar-in/rules/enhanciar-in-rules.yml
  title: ''
  type: Spectral
  url: rules/enhanciar-in-rules.yml
- group: design
  href: https://artifacts.apis.io/enhanciar-in/json-ld/enhanciar-in-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enhanciar-in-context.jsonld
- group: design
  href: https://artifacts.apis.io/enhanciar-in/vocabulary/enhanciar-in-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enhanciar-in-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enhanciar-in/data-model/enhanciar-in-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enhanciar-in-data-model.yml
- group: operate
  href: https://artifacts.apis.io/enhanciar-in/changelog/enhanciar-in-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enhanciar-in-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://enhanciar.in/security
- group: design
  href: https://artifacts.apis.io/enhanciar-in/conformance/enhanciar-in-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enhanciar-in-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enhanciar-in/llms/enhanciar-in-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enhanciar-in-llms.txt
- group: agent
  href: https://artifacts.apis.io/enhanciar-in/well-known/enhanciar-in-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enhanciar-in-well-known.yml
- group: other
  href: https://artifacts.apis.io/enhanciar-in/hosts/enhanciar-in-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enhanciar-in-hosts.yml
- group: other
  href: https://artifacts.apis.io/enhanciar-in/vendors/enhanciar-in-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enhanciar-in-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enhanciar.in/terms
- group: operate
  title: ''
  type: Support
  url: https://enhanciar.in/support
- group: auth
  title: ''
  type: Security
  url: https://enhanciar.in/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enhanciar.in/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://enhanciar.in/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enhanciar
- group: docs
  title: ''
  type: Documentation
  url: https://enhanciar.in/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://enhanciar.in/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://enhanciar.in/guides/onboarding-engineers-large-codebase
- group: auth
  href: https://artifacts.apis.io/enhanciar-in/security/enhanciar-in-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enhanciar-in-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/enhanciar-in/security/enhanciar-in-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enhanciar-in-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enhanciar.in/
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec found on the provider's hosts.
  evidence:
  - status: 404
    url: https://enhanciar.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Enhanciar provides an AI-powered company brain that answers questions across your team's tools such as Slack, Gmail, Drive, Notion, Jira, and more. It connects to GitHub, Confluence, Linear, Zendesk, databases and websites, delivering plain‑English answers with source links and draft follow‑ups like tickets or emails. The platform offers a unified knowledge base, AI code review, and workflow automation, all configurable via its API and MCP server.
image: https://enhanciar.in/og-image-v2.png
json_schemas:
- name: GetEnhanciarApiV1WikiPageTextTokenizationResponse
  property_count: 3
  slug: enhanciar-in-get-enhanciar-api-v1-wiki-page-text-tokenization-response
- name: GetEnhanciarApiV1WikiPagesResponse
  property_count: 3
  slug: enhanciar-in-get-enhanciar-api-v1-wiki-pages-response
- name: PostApiQueryRequest
  property_count: 2
  slug: enhanciar-in-post-api-query-request
- name: PostApiV1QueryRequest
  property_count: 2
  slug: enhanciar-in-post-api-v1-query-request
- name: PostApiV1QueryResponse
  property_count: 3
  slug: enhanciar-in-post-api-v1-query-response
- name: PostEnhanciarApiV1QueryResponse
  property_count: 3
  slug: enhanciar-in-post-enhanciar-api-v1-query-response
jsonld:
- class_count: 10
  name: Enhanciar In Context
  property_count: 9
  slug: enhanciar-in-context
layout: provider
modified: '2026-11-06'
name: Enhanciar
nav: Providers
network: true
overview: 'Enhanciar is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Enhanciar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Enhanciar''s developer surface includes changelog, support, pricing, documentation, getting-started guide, and 20 more developer resources.'
plans:
- name: Enhanciar Plans Pricing
  plan_count: 3
  slug: enhanciar-in-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Enhanciar API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: enhanciar-in-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 36.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.47
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enhanciar Domain Security
  slug: enhanciar-in-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Enhanciar Trust Center
  slug: enhanciar-in-trust-center
  summary_line: trust center published
slug: enhanciar-in
tags:
- Company
website: https://enhanciar.in/
---
