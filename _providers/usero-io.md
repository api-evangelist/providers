---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://usero.io
  baseurl_source: declared
  description: Usero API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Usero API
  slug: usero-io-api
artifact_total: 15
asyncapis:
- description: ''
  name: Usero Io Webhooks
  slug: usero-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/usero-io/plans/usero-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usero-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usero-io/rules/usero-io-rules.yml
  title: ''
  type: Spectral
  url: rules/usero-io-rules.yml
- group: design
  href: https://artifacts.apis.io/usero-io/json-ld/usero-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usero-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/usero-io/vocabulary/usero-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usero-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usero-io/asyncapi/usero-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/usero-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/usero-io/data-model/usero-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usero-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/usero-io/security/usero-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/usero-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usero-io/authentication/usero-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usero-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/usero-io/conformance/usero-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usero-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usero-io/llms/usero-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usero-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/usero-io/mcp/usero-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usero-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/usero-io/well-known/usero-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usero-io-security.txt
- group: auth
  href: https://artifacts.apis.io/usero-io/well-known/usero-io-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/usero-io-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/usero-io/well-known/usero-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usero-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/usero-io/hosts/usero-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usero-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/usero-io/vendors/usero-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usero-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://usero.io/feature/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usero.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usero.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://usero.io/pricing
- group: start
  title: ''
  type: Login
  url: https://usero.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WillSmithTE
- group: operate
  title: ''
  type: ChangeLog
  url: https://usero.io/feature/changelog
- group: company
  title: ''
  type: Blog
  url: https://usero.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://usero.io/docs/index
- group: docs
  title: ''
  type: Documentation
  url: https://dev.usero.io/
- group: auth
  href: https://artifacts.apis.io/usero-io/security/usero-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/usero-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/usero-io/security/usero-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usero-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usero.io/
created: '2026-11-27'
description: Usero provides a feedback widget and support inbox that captures user bug reports, replays, and context, delivering them directly to engineers. The platform aggregates feedback from multiple channels like Discord, GitHub, Linear, Jira, Gmail, and CSV, presenting it in a unified dashboard. It aims to shorten the feedback loop for B2B SaaS teams, dev‑tool makers, and support agents, enabling faster issue resolution without ticket queues. Users can start for free, view live demos, and integrate via a simple API endpoint.
image: https://usero.io/imgs/both-devices-without-background.png
json_schemas:
- name: PostApiFeedbackRequest
  property_count: 2
  slug: usero-io-post-api-feedback-request
- name: PostApiFeedbackResponse
  property_count: 2
  slug: usero-io-post-api-feedback-response
- name: PostApiScreenshotsResponse
  property_count: 2
  slug: usero-io-post-api-screenshots-response
- name: PostApiV1ClientsClientidFeedbackReopenRequest
  property_count: 2
  slug: usero-io-post-api-v1-clients-clientid-feedback-reopen-request
- name: PostApiV1ClientsClientidFeedbackReopenResponse
  property_count: 1
  slug: usero-io-post-api-v1-clients-clientid-feedback-reopen-response
- name: PostApiV1ClientsClientidFeedbackResolveRequest
  property_count: 2
  slug: usero-io-post-api-v1-clients-clientid-feedback-resolve-request
jsonld:
- class_count: 6
  name: Usero Io Context
  property_count: 9
  slug: usero-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at usero.io.
  name: Usero MCP Server
  slug: usero-io-mcp-yml
modified: '2026-11-27'
name: Usero
nav: Providers
network: true
overview: 'Usero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Feedback, Session Replay, and B2B SaaS.


  The Usero catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Usero''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: Usero Plans Pricing
  plan_count: 3
  slug: usero-io-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Usero API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: usero-io-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 43.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.16
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 32.2
    developer_ergonomics: 34.9
    discoverability: 76.7
    operational_transparency: 35.7
  previous_composite: 46.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Usero Authentication
  slug: usero-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Usero Domain Security
  slug: usero-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Usero Vulnerability Disclosure
  slug: usero-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: usero-io
tags:
- Feedback
- Session Replay
- B2B SaaS
website: https://usero.io/
---
