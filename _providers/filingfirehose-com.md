---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: filingfirehose-com Agentic Access
  operation_count: 8
  slug: filingfirehose-com-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- description: The billing API from filingfirehose-com — 1 operation(s) for billing.
  name: filingfirehose-com Billing API
  phrasing_intents:
  - id: stripe_webhook_v1_billing_stripe_webhook_post
    intent: Verify and dispatch Stripe billing webhooks
    question: How does FilingFirehose verify Stripe webhook signatures?
  phrasing_ops: 1
  slug: filingfirehose-com-billing-api
- description: The filings API from filingfirehose-com — 3 operation(s) for filings.
  name: filingfirehose-com Filings API
  phrasing_intents:
  - id: get_8k_filings_v1_filings_8_k_get
    intent: List 8-K filings
    question: Which companies filed 8-Ks mentioning a change of control?
  - id: get_s3_filings_v1_filings_s3_get
    intent: List S-3 shelf and takedown filings
    question: Which companies have shelf takedowns filed on an S-3?
  - id: get_13_filings_v1_filings_13d_get
    intent: List 13D filings
    question: Which activist investors are showing up in 13D filings?
  phrasing_ops: 3
  slug: filingfirehose-com-filings-api
- description: The meta API from filingfirehose-com — 1 operation(s) for meta.
  name: filingfirehose-com Meta API
  phrasing_intents:
  - id: health_v1_health_get
    intent: Check the filing firehose service health
    question: Is the filing firehose service up?
  phrasing_ops: 1
  slug: filingfirehose-com-meta-api
- description: The public API from filingfirehose-com — 3 operation(s) for public.
  name: filingfirehose-com Public API
  phrasing_intents:
  - id: public_8k_v1_public_8k_get
    intent: List recent 8-K filings
    question: What has a company filed in an 8-K over the last 72 hours?
  - id: public_13d_v1_public_13d_get
    intent: List recent 13D filings
    question: Who is buying a large stake in a company, per 13D filings?
  - id: public_atm_v1_public_atm_get
    intent: List recent ATM offerings
    question: What companies are doing at-the-market offerings?
  phrasing_ops: 3
  slug: filingfirehose-com-public-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/filingfirehose-com/capabilities/filingfirehose-com-capability-edges.yml
  title: filingfirehose-com Business Capability Map
  type: CapabilityMap
  url: capabilities/filingfirehose-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/filingfirehose-com/agentic-access/filingfirehose-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filingfirehose-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/filingfirehose-com/plans/filingfirehose-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filingfirehose-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filingfirehose-com/rules/filingfirehose-com-rules.yml
  title: ''
  type: Spectral
  url: rules/filingfirehose-com-rules.yml
- group: design
  href: https://artifacts.apis.io/filingfirehose-com/json-ld/filingfirehose-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filingfirehose-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/filingfirehose-com/vocabulary/filingfirehose-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filingfirehose-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filingfirehose-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filingfirehose-com/data-model/filingfirehose-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filingfirehose-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/filingfirehose-com/errors/filingfirehose-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filingfirehose-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filingfirehose-com/conformance/filingfirehose-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filingfirehose-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/filingfirehose-com/mcp/filingfirehose-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/filingfirehose-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/filingfirehose-com/mcp/filingfirehose-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filingfirehose-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/filingfirehose-com/hosts/filingfirehose-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filingfirehose-com-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://filingfirehose.com/whales/holdings/TEAM
- group: company
  title: ''
  type: Blog
  url: https://filingfirehose.com/blog
- group: auth
  href: https://artifacts.apis.io/filingfirehose-com/security/filingfirehose-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filingfirehose-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filingfirehose.com/
- group: docs
  title: ''
  type: Documentation
  url: https://filingfirehose.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://filingfirehose.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://filingfirehose.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filingfirehose.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filingfirehose.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:info@filingfirehose.com
- group: start
  title: ''
  type: SignUp
  url: https://filingfirehose.com/trial
- group: commercial
  href: https://artifacts.apis.io/filingfirehose-com/terms/filingfirehose-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/filingfirehose-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/filingfirehose-com/privacy/filingfirehose-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/filingfirehose-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/filingfirehose-com/eligibility/filingfirehose-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/filingfirehose-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/filingfirehose-com/data-license/filingfirehose-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/filingfirehose-com-data-license.yml
created: '2026-10-30'
description: FilingFirehose provides a JSON API that delivers structured, normalized SEC EDGAR filings, including detailed 8‑K body‑text parsing, activist 13D tagging, and ATM offering detection. The service offers a free tier and paid plans starting at $29 per month, targeting retail traders, small funds, and fintech analysts. It also supplies CSV exports, webhooks for new filings, and email support, with higher‑tier plans offering full historical archives and priority SLA.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/default.png
json_schemas:
- name: FilingsResponse
  property_count: 2
  slug: filingfirehose-com-filings-response
jsonld:
- class_count: 6
  name: Filingfirehose Com Context
  property_count: 28
  slug: filingfirehose-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at filingfirehose.com.
  name: filingfirehose-com MCP Server
  slug: filingfirehose-com-mcp-yml
modified: '2026-10-30'
name: filingfirehose-com
nav: Providers
network: true
overview: 'filingfirehose-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Filings API, Meta API, and 1 more. Tagged areas include SEC, EDGAR, Finance, Data API, and JSON.


  The filingfirehose-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  filingfirehose-com''s developer surface includes engineering blog, documentation, API reference, pricing, support, signup flow, and 22 more developer resources.'
plans:
- name: filingfirehose-com Plans Pricing
  plan_count: 3
  slug: filingfirehose-com-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: filingfirehose-com Rate Limits
  slug: filingfirehose-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: filingfirehose-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: filingfirehose-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 20.6
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 33
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 29.5
    discoverability: 61.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/filingfirehose-com/filingfirehose-com-2026-11-03T132004.png
security:
- kind: authentication
  name: filingfirehose-com Authentication
  slug: filingfirehose-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: filingfirehose-com Domain Security
  slug: filingfirehose-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: search-13d-filings
  slug: filingfirehose-com-search-13d
  url: https://artifacts.apis.io/filingfirehose-com/skills/filingfirehose-com-search-13d.md
- name: search-8k-filings
  slug: filingfirehose-com-search-8k
  url: https://artifacts.apis.io/filingfirehose-com/skills/filingfirehose-com-search-8k.md
slug: filingfirehose-com
tags:
- SEC
- EDGAR
- Finance
- Data API
- JSON
website: https://filingfirehose.com/
---
