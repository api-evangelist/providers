---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Wauldo provides AI-powered document assistance and support APIs as described in their documentation.
  name: Wauldo API
  slug: wauldo-api
- baseURL: https://api.wauldo.com
  baseurl_source: declared
  description: Wauldo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Wauldo API
  slug: wauldo-com-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/wauldo-com/capabilities/wauldo-com-capability-edges.yml
  title: Wauldo Business Capability Map
  type: CapabilityMap
  url: capabilities/wauldo-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wauldo-com/plans/wauldo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wauldo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/wauldo-com/rules/wauldo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wauldo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wauldo-com/json-ld/wauldo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wauldo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/wauldo-com/vocabulary/wauldo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wauldo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wauldo-com/data-model/wauldo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wauldo-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/wauldo-com/changelog/wauldo-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wauldo-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/wauldo-com/conformance/wauldo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wauldo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wauldo-com/llms/wauldo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wauldo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wauldo-com/well-known/wauldo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wauldo-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wauldo-com/well-known/wauldo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wauldo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wauldo-com/hosts/wauldo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wauldo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wauldo-com/vendors/wauldo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wauldo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wauldo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://wauldo.com/use-cases/support
- group: auth
  title: ''
  type: Security
  url: https://wauldo.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wauldo.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wauldoai
- group: operate
  title: ''
  type: ChangeLog
  url: https://wauldo.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.wauldo.com</code
- group: auth
  href: https://artifacts.apis.io/wauldo-com/security/wauldo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wauldo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wauldo-com/security/wauldo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wauldo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wauldo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wauldo.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://wauldo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://wauldo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://wauldo.com/docs#quickstart
coverage:
  checked: '2026-11-28'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://wauldo.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: 'wauldo-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://wauldo.com/img/og-agents.png
json_schemas:
- name: GetV1AnalyticsResponse
  property_count: 5
  slug: wauldo-com-get-v1-analytics-response
- name: GetV1InsightsResponse
  property_count: 9
  slug: wauldo-com-get-v1-insights-response
- name: GetV1ModelsResponse
  property_count: 4
  slug: wauldo-com-get-v1-models-response
- name: PostV1AgentsIdRunsRequest
  property_count: 6
  slug: wauldo-com-post-v1-agents-id-runs-request
- name: PostV1VerifyResponse
  property_count: 8
  slug: wauldo-com-post-v1-verify-response
- name: PostV1WorkflowsRequest
  property_count: 3
  slug: wauldo-com-post-v1-workflows-request
jsonld:
- class_count: 44
  name: Wauldo Com Context
  property_count: 91
  slug: wauldo-com-context
layout: provider
modified: '2026-11-28'
name: Wauldo
nav: Providers
network: true
overview: 'Wauldo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Verification, LLM agents, RAG pipelines, and AI Support.


  The Wauldo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wauldo''s developer surface includes changelog, support, documentation, pricing, engineering blog, getting-started guide, and 21 more developer resources.'
plans:
- name: Wauldo Plans Pricing
  plan_count: 5
  slug: wauldo-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Wauldo API Rules
  rule_count: 46
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 3
  slug: wauldo-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 32.6
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wauldo Domain Security
  slug: wauldo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wauldo Vulnerability Disclosure
  slug: wauldo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wauldo-com
tags:
- Verification
- LLM agents
- RAG pipelines
- AI Support
website: https://wauldo.com/
---
