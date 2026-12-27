---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Zyphe Agentic Access
  operation_count: 45
  slug: zyphe-com-agentic-access
  summary_line: 45 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: The Flows API from Zyphe — 1 operation(s) for flows.
  name: Zyphe Flows API
  slug: zyphe-com-flows-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: 'The SDK: AML API from Zyphe — 1 operation(s) for sdk: aml.'
  name: 'Zyphe SDK: AML API'
  slug: zyphe-com-sdk-aml-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: 'The SDK: External alerts API from Zyphe — 1 operation(s) for sdk: external alerts.'
  name: 'Zyphe SDK: External alerts API'
  slug: zyphe-com-sdk-external-alerts-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: 'The SDK: KYB API from Zyphe — 18 operation(s) for sdk: kyb.'
  name: 'Zyphe SDK: KYB API'
  slug: zyphe-com-sdk-kyb-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: 'The SDK: Organizations API from Zyphe — 9 operation(s) for sdk: organizations.'
  name: 'Zyphe SDK: Organizations API'
  slug: zyphe-com-sdk-organizations-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: 'The SDK: TIN Check API from Zyphe — 3 operation(s) for sdk: tin check.'
  name: 'Zyphe SDK: TIN Check API'
  slug: zyphe-com-sdk-tin-check-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: 'The SDK: Verification Requests API from Zyphe — 6 operation(s) for sdk: verification requests.'
  name: 'Zyphe SDK: Verification Requests API'
  slug: zyphe-com-sdk-verification-requests-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: The Transaction Monitoring API from Zyphe — 2 operation(s) for transaction monitoring.
  name: Zyphe Transaction Monitoring API
  slug: zyphe-com-transaction-monitoring-api
- baseURL: https://api.zyphe.com
  baseurl_source: declared
  description: The Verification Requests API from Zyphe — 2 operation(s) for verification requests.
  name: Zyphe Verification Requests API
  slug: zyphe-com-verification-requests-api
artifact_total: 27
asyncapis:
- description: ''
  name: Zyphe Com Webhooks
  slug: zyphe-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/zyphe-com/capabilities/zyphe-com-capability-edges.yml
  title: Zyphe Business Capability Map
  type: CapabilityMap
  url: capabilities/zyphe-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zyphe.com/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/zyphe-com/agentic-access/zyphe-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zyphe-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zyphe-com/plans/zyphe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zyphe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zyphe-com/rules/zyphe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zyphe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zyphe-com/json-ld/zyphe-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zyphe-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/zyphe-com/vocabulary/zyphe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zyphe-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zyphe-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zyphe-com/asyncapi/zyphe-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zyphe-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zyphe-com/data-model/zyphe-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zyphe-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zyphe.com/security
- group: design
  href: https://artifacts.apis.io/zyphe-com/errors/zyphe-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zyphe-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zyphe-com/conformance/zyphe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zyphe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zyphe-com/llms/zyphe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zyphe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zyphe-com/well-known/zyphe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zyphe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zyphe-com/hosts/zyphe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zyphe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zyphe-com/vendors/zyphe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zyphe-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zyphe.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.zyphe.com/resources/news
- group: start
  title: ''
  type: Login
  url: https://verify.zyphe.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zyphe.com</span
- group: auth
  href: https://artifacts.apis.io/zyphe-com/authentication/zyphe-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zyphe-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zyphe-com/security/zyphe-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zyphe-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zyphe-com/security/zyphe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zyphe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zyphe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zyphe.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.zyphe.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zyphe.com/developers
- group: operate
  title: ''
  type: Support
  url: https://www.zyphe.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.zyphe.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zyphe.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zyphe.com/privacy-policy
created: '2026-11-29'
description: Zyphe provides AI‑driven compliance agents that perform KYC, KYB and AML reviews. The service operates managed review queues or verification APIs that integrate with a client’s existing tools, returning case files with evidence, reasoning and open items for human approval. It is aimed at compliance teams and product/engineering teams that need identity, business verification and anti‑money‑laundering screening capabilities.
image: https://www.zyphe.com/images/og-agentic-compliance-v1.png
json_schemas:
- name: FlowResult
  property_count: 23
  slug: zyphe-com-flow-result
- name: KybDocumentRequest
  property_count: 19
  slug: zyphe-com-kyb-document-request
- name: KybResult
  property_count: 24
  slug: zyphe-com-kyb-result
- name: TinCheckResponse
  property_count: 16
  slug: zyphe-com-tin-check-response
- name: TmIngestTransactionRequest
  property_count: 14
  slug: zyphe-com-tm-ingest-transaction-request
- name: TmTransactionResponse
  property_count: 27
  slug: zyphe-com-tm-transaction-response
jsonld:
- class_count: 120
  name: Zyphe Com Context
  property_count: 361
  slug: zyphe-com-context
layout: provider
modified: '2026-11-29'
name: Zyphe
nav: Providers
network: true
overview: 'Zyphe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Flows API, SDK: AML API, SDK: External alerts API, and 6 more. Tagged areas include Artificial Intelligence, Compliance, KYC, KYB, and AML.


  The Zyphe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zyphe''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Zyphe Plans Pricing
  plan_count: 1
  slug: zyphe-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Zyphe API Rules
  rule_count: 54
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 14
  slug: zyphe-com-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 69.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zyphe Authentication
  slug: zyphe-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Zyphe Domain Security
  slug: zyphe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zyphe Trust Center
  slug: zyphe-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 4
skills:
- name: zyphe-com-add-ubo-and-send-reminder
  slug: zyphe-com-add-ubo-and-send-reminder
  url: https://artifacts.apis.io/zyphe-com/skills/zyphe-com-add-ubo-and-send-reminder.md
- name: zyphe-com-fetch-flow-document-report
  slug: zyphe-com-fetch-flow-document-report
  url: https://artifacts.apis.io/zyphe-com/skills/zyphe-com-fetch-flow-document-report.md
- name: zyphe-com-run-tin-check
  slug: zyphe-com-run-tin-check
  url: https://artifacts.apis.io/zyphe-com/skills/zyphe-com-run-tin-check.md
- name: zyphe-com-sdk-verification-flow
  slug: zyphe-com-sdk-verification-flow
  url: https://artifacts.apis.io/zyphe-com/skills/zyphe-com-sdk-verification-flow.md
slug: zyphe-com
tags:
- Artificial Intelligence
- Compliance
- KYC
- KYB
- AML
website: https://zyphe.com/
---
