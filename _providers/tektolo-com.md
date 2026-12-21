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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: tektolo-com Agentic Access
  operation_count: 39
  slug: tektolo-com-agentic-access
  summary_line: 39 operations · 31 acting
api_count: 1
apis:
- baseURL: https://tektolo.com
  baseurl_source: declared
  conformant_ops: 0
  description: The catalog API from tektolo-com — 2 operation(s) for catalog.
  name: tektolo-com Catalog API
  slug: tektolo-com-catalog-api
- baseURL: https://tektolo.com
  baseurl_source: declared
  description: The deposit-settlement API from tektolo-com — 7 operation(s) for deposit-settlement.
  name: tektolo-com Deposit Settlement API
  slug: tektolo-com-deposit-settlement-api
- baseURL: https://tektolo.com
  baseurl_source: declared
  description: The feedback API from tektolo-com — 1 operation(s) for feedback.
  name: tektolo-com Feedback API
  slug: tektolo-com-feedback-api
- baseURL: https://tektolo.com
  baseurl_source: declared
  description: The keys API from tektolo-com — 1 operation(s) for keys.
  name: tektolo-com Keys API
  slug: tektolo-com-keys-api
- baseURL: https://tektolo.com
  baseurl_source: declared
  conformant_ops: 1
  description: The property-turnover API from tektolo-com — 9 operation(s) for property-turnover.
  name: tektolo-com Property Turnover API
  slug: tektolo-com-property-turnover-api
- baseURL: https://tektolo.com
  baseurl_source: declared
  description: The rules history API from tektolo-com — 4 operation(s) for rules history.
  name: tektolo-com rules history API
  slug: tektolo-com-rules-history-api
- baseURL: https://tektolo.com
  baseurl_source: declared
  description: The verify API from tektolo-com — 1 operation(s) for verify.
  name: tektolo-com Verify API
  slug: tektolo-com-verify-api
- baseURL: https://tektolo.com
  baseurl_source: declared
  description: The x402 API from tektolo-com — 13 operation(s) for x402.
  name: tektolo-com X402 API
  slug: tektolo-com-x402-api
artifact_total: 24
asyncapis:
- description: ''
  name: Tektolo Com Webhooks
  slug: tektolo-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/tektolo-com/agentic-access/tektolo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tektolo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tektolo-com/plans/tektolo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tektolo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tektolo-com/rules/tektolo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tektolo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tektolo-com/json-ld/tektolo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tektolo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tektolo-com/vocabulary/tektolo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tektolo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tektolo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tektolo-com/asyncapi/tektolo-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tektolo-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tektolo-com/data-model/tektolo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tektolo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tektolo-com/errors/tektolo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tektolo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tektolo-com/conformance/tektolo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tektolo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tektolo-com/llms/tektolo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tektolo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/tektolo-com/mcp/tektolo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tektolo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tektolo-com/mcp/tektolo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tektolo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tektolo-com/well-known/tektolo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tektolo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tektolo-com/hosts/tektolo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tektolo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tektolo-com/vendors/tektolo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tektolo-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://tektolo.com/changelog
- group: auth
  href: https://artifacts.apis.io/tektolo-com/security/tektolo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tektolo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tektolo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tektolo.com/reference/
- group: docs
  title: ''
  type: APIReference
  url: https://tektolo.com/reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://tektolo.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tektolo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tektolo.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tektolo
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/tektolo
- group: commercial
  href: https://artifacts.apis.io/tektolo-com/terms/tektolo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tektolo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tektolo-com/privacy/tektolo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tektolo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tektolo-com/eligibility/tektolo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tektolo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tektolo-com/ai-preferences/tektolo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tektolo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tektolo-com/data-license/tektolo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tektolo-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tektolo/skills
created: '2026-10-30'
description: Tektolo builds small, reliable tools for real-world operations work. Each one is a tested engine over rules with sources. You can use it on the web, from your AI assistant, or over an API, and each way runs the same engine and the same rules.
finops:
- has_sources: true
  method: derived
  name: tektolo-com Finops
  primary_unit: ''
  service_category: ''
  slug: tektolo-com-finops
  template: true
image: https://tektolo.com/static/brand/icon-512.png?v=1cd99ad9b1
json_schemas:
- name: FeedbackIn
  property_count: 15
  slug: tektolo-com-feedback-in
- name: PropertyTurnoverQuickEstimatePaidResponse
  property_count: 11
  slug: tektolo-com-property-turnover-quick-estimate-paid-response
- name: QuickEstimateRequest
  property_count: 15
  slug: tektolo-com-quick-estimate-request
- name: ScopeRequest
  property_count: 12
  slug: tektolo-com-scope-request
- name: SettleRequest
  property_count: 49
  slug: tektolo-com-settle-request
- name: VerifyResponse
  property_count: 18
  slug: tektolo-com-verify-response
jsonld:
- class_count: 120
  name: Tektolo Com Context
  property_count: 622
  slug: tektolo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at tektolo.com.
  name: tektolo-com MCP Server
  slug: tektolo-com-mcp-yml
modified: '2026-10-30'
name: tektolo-com
nav: Providers
network: true
overview: 'tektolo-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalog API, Deposit Settlement API, Feedback API, and 5 more. Tagged areas include Company, Tools, Artificial Intelligence, Automation, and Reliability.


  The tektolo-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  tektolo-com''s developer surface includes changelog, documentation, API reference, pricing, and 28 more developer resources.'
plans:
- name: tektolo-com Plans Pricing
  plan_count: 3
  slug: tektolo-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: tektolo-com API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: tektolo-com-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.48
  coverage:
    artifact_dirs: 33
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 24.9
    discoverability: 85.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tektolo-com/tektolo-com-2026-11-03T144409.png
security:
- kind: domain-security
  name: tektolo-com Domain Security
  slug: tektolo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: deposit-settlement
  slug: tektolo-com-deposit-settlement-skill
- name: property-turnover
  slug: tektolo-com-property-turnover-skill
slug: tektolo-com
tags:
- Company
- Tools
- Artificial Intelligence
- Automation
- Reliability
website: https://tektolo.com/
---
