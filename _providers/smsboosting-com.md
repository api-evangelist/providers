---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API providing quote, send, status, balance, and history endpoints as documented.
  name: SMS Boosting API
  slug: sms-boosting-api
- description: SMSBoosting API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: SMSBoosting API
  slug: smsboosting-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/smsboosting-com/plans/smsboosting-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smsboosting-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/smsboosting-com/rules/smsboosting-com-rules.yml
  title: ''
  type: Spectral
  url: rules/smsboosting-com-rules.yml
- group: design
  href: https://artifacts.apis.io/smsboosting-com/json-ld/smsboosting-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smsboosting-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/smsboosting-com/vocabulary/smsboosting-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smsboosting-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smsboosting-com/data-model/smsboosting-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smsboosting-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/smsboosting-com/conformance/smsboosting-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smsboosting-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/smsboosting-com/llms/smsboosting-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/smsboosting-com-llms.txt
- group: build
  href: https://artifacts.apis.io/smsboosting-com/mcp/smsboosting-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/smsboosting-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/smsboosting-com/mcp/smsboosting-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/smsboosting-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/smsboosting-com/hosts/smsboosting-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smsboosting-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://smsboosting.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://smsboosting.com/category/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://smsboosting.com/automated-messages-guide/
- group: auth
  href: https://artifacts.apis.io/smsboosting-com/security/smsboosting-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smsboosting-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smsboosting.com/
- group: docs
  title: ''
  type: Documentation
  url: https://smsboosting.com/api-support/
- group: commercial
  title: ''
  type: Pricing
  url: https://smsboosting.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smsboosting.com/terms-of-service/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://smsboosting.com/mcp
  - status: 200
    url: https://smsboosting.com/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: SMSBoosting is a global SMS platform and bulk SMS service provider offering marketing, OTP, notification, and transactional messaging via web, API, and AI agent tools. The company delivers scalable messaging solutions for businesses, supporting bulk SMS campaigns, two‑factor authentication, and real‑time notifications. Their public REST API includes endpoints for quoting, sending messages, checking balance, and retrieving delivery status, documented at https://smsboosting.com/api-support/.
json_schemas:
- name: GetSendResponse
  property_count: 4
  slug: smsboosting-com-get-send-response
- name: PostRequest
  property_count: 2
  slug: smsboosting-com-post-request
- name: PostResponse
  property_count: 2
  slug: smsboosting-com-post-response
- name: PostSendRequest
  property_count: 6
  slug: smsboosting-com-post-send-request
- name: PostV1MessagesBatchRequest
  property_count: 3
  slug: smsboosting-com-post-v1-messages-batch-request
jsonld:
- class_count: 5
  name: Smsboosting Com Context
  property_count: 17
  slug: smsboosting-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at smsboosting.com requiring an API key.
  name: SMSBoosting MCP Server
  slug: smsboosting-com-mcp-yml
modified: '2026-12-25'
name: SMSBoosting
nav: Providers
network: true
overview: 'SMSBoosting is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SMS, Messaging, and Bulk SMS.


  The SMSBoosting catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SMSBoosting''s developer surface includes engineering blog, getting-started guide, documentation, pricing, and 14 more developer resources.'
plans:
- name: SMSBoosting Plans Pricing
  plan_count: 4
  slug: smsboosting-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: SMSBoosting API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: smsboosting-com-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 20.4
      score: 12.2
      weight: 0.15
    base: 29.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 23.3
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SMSBoosting Domain Security
  slug: smsboosting-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: smsboosting-com
tags:
- Company
- SMS
- Messaging
- Bulk SMS
website: https://smsboosting.com/
---
