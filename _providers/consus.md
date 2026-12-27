---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Consus Agentic Access
  operation_count: 16
  slug: consus-agentic-access
  summary_line: 16 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.consus.io
  baseurl_source: declared
  description: Endpoints that generate model output.
  name: Consus Inference API
  slug: consus-inference-api
- baseURL: https://api.consus.io
  baseurl_source: declared
  description: Manage your organization's keys, spend, and request logs. Requires a management key.
  name: Consus Management API
  slug: consus-management-api
- baseURL: https://api.consus.io
  baseurl_source: declared
  description: Discover which models are available.
  name: Consus Models API
  slug: consus-models-api
- baseURL: https://api.consus.io
  baseurl_source: declared
  description: Service health.
  name: Consus System API
  slug: consus-system-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/consus/agentic-access/consus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/consus-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/consus/rate-limits/consus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/consus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/consus/plans/consus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/consus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/consus/rules/consus-rules.yml
  title: ''
  type: Spectral
  url: rules/consus-rules.yml
- group: design
  href: https://artifacts.apis.io/consus/json-ld/consus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/consus-context.jsonld
- group: design
  href: https://artifacts.apis.io/consus/vocabulary/consus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/consus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/consus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/consus/data-model/consus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/consus-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://consus.io/compliance
- group: auth
  href: https://artifacts.apis.io/consus/authentication/consus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/consus-authentication.yml
- group: design
  href: https://artifacts.apis.io/consus/errors/consus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/consus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/consus/conformance/consus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/consus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/consus/llms/consus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/consus-llms.txt
- group: other
  href: https://artifacts.apis.io/consus/a2a/consus-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/consus-a2a.yml
- group: agent
  href: https://artifacts.apis.io/consus/well-known/consus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/consus-well-known.yml
- group: other
  href: https://artifacts.apis.io/consus/hosts/consus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/consus-hosts.yml
- group: other
  href: https://artifacts.apis.io/consus/vendors/consus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/consus-vendors.yml
- group: build
  href: https://artifacts.apis.io/consus/packages/consus-packages.yml
  title: ''
  type: SDKs
  url: packages/consus-packages.yml
- group: build
  href: https://artifacts.apis.io/consus/packages/consus-packages.yml
  title: ''
  type: Packages
  url: packages/consus-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://gateway.consus.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gateway.consus.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://consus.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://consus.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://gateway.consus.io/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://gateway.consus.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/consus/security/consus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/consus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/consus/security/consus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/consus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.consus.io
created: '2026-12-14'
description: Consus provides a compliant AI gateway tailored for US defense contractors, offering FedRAMP‑equivalent security at the High baseline, ITAR compliance, and zero data retention. The platform supplies the necessary evidence for CMMC assessments, ensuring strict data handling and robust protection for sensitive defense workloads. It aims to simplify secure AI integration while meeting stringent government standards.
image: https://consus.io/consus_logo_lockup.png
json_schemas:
- name: ChatCompletionResponse
  property_count: 7
  slug: consus-chat-completion-response
- name: ManagementKeyDetail
  property_count: 13
  slug: consus-management-key-detail
- name: MessagesRequest
  property_count: 8
  slug: consus-messages-request
- name: MintKeyRequest
  property_count: 6
  slug: consus-mint-key-request
- name: OrgSummary
  property_count: 15
  slug: consus-org-summary
- name: ResponsesRequest
  property_count: 14
  slug: consus-responses-request
jsonld:
- class_count: 23
  name: Consus Context
  property_count: 91
  slug: consus-context
layout: provider
modified: '2026-12-14'
name: Consus
nav: Providers
network: true
overview: 'Consus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Inference API, Management API, Models API, and 1 more. Tagged areas include Artificial Intelligence, Security, Government, Compliance, and Defense.


  The Consus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Consus'' developer surface includes authentication, pricing, engineering blog, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: Consus Plans Pricing
  plan_count: 2
  slug: consus-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Consus Rate Limits
  slug: consus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Consus API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: consus-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 13.3
      score: 23.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 75.2
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 53.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Consus Authentication
  slug: consus-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Consus Domain Security
  slug: consus-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: trust-center
  name: Consus Trust Center
  slug: consus-trust-center
  summary_line: SOC 2, FedRAMP, FIPS 140
skill_count: 1
skills:
- name: consus-manage-keys
  slug: consus-manage-keys
  url: https://artifacts.apis.io/consus/skills/consus-manage-keys.md
slug: consus
tags:
- Artificial Intelligence
- Security
- Government
- Compliance
- Defense
website: https://www.consus.io
---
