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
    markdown_negotiation: true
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Lyzr provides a private AI infrastructure platform with APIs for building agents, managing models, and governance. Documentation is at https://docs.lyzr.ai. No public machine‑readable contract was fou
  name: Lyzr API
  slug: lyzr-api-2
- baseURL: https://agent-prod.studio.lyzr.ai
  baseurl_source: declared
  description: Lyzr API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Lyzr API
  slug: lyzr-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/lyzr/plans/lyzr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lyzr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lyzr/rules/lyzr-rules.yml
  title: ''
  type: Spectral
  url: rules/lyzr-rules.yml
- group: design
  href: https://artifacts.apis.io/lyzr/json-ld/lyzr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lyzr-context.jsonld
- group: design
  href: https://artifacts.apis.io/lyzr/vocabulary/lyzr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lyzr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lyzr/data-model/lyzr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lyzr-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.lyzr.ai/
- group: design
  href: https://artifacts.apis.io/lyzr/conformance/lyzr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lyzr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lyzr/llms/lyzr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyzr-llms.txt
- group: other
  href: https://artifacts.apis.io/lyzr/a2a/lyzr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lyzr-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lyzr/well-known/lyzr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lyzr-well-known.yml
- group: build
  href: https://artifacts.apis.io/lyzr/packages/lyzr-packages.yml
  title: ''
  type: SDKs
  url: packages/lyzr-packages.yml
- group: build
  href: https://artifacts.apis.io/lyzr/packages/lyzr-packages.yml
  title: ''
  type: Packages
  url: packages/lyzr-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lyzr.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lyzr.ai/resources/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lyzr.ai/enterprise/get-started/quickstart
- group: auth
  href: https://artifacts.apis.io/lyzr/security/lyzr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lyzr-trust-center.yml
- group: other
  href: https://artifacts.apis.io/lyzr/hosts/lyzr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lyzr-hosts.yml
- group: other
  href: https://artifacts.apis.io/lyzr/vendors/lyzr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lyzr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lyzr/security/lyzr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyzr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lyzr.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lyzr.ai
- group: company
  title: ''
  type: Blog
  url: https://www.lyzr.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lyzr.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.lyzr.ai/contact
coverage:
  checked: '2026-12-19'
  detail: The provider's website https://www.lyzr.ai loads but offers no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.lyzr.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lyzr provides a private AI infrastructure platform for enterprises, enabling on‑premise or VPC‑hosted deployment of AI agents, models, and workflows. The solution offers air‑gapped operation, fine‑tuning of open models, and comprehensive governance, security, and compliance features such as ISO 27001, SOC 2, GDPR, HIPAA, and CCPA. Lyzr serves sectors including banking, insurance, healthcare, and government, and integrates with major cloud providers like AWS, Azure, and Google Cloud.
image: https://www.lyzr.ai/wp-content/uploads/2026/11/Lyzr-og.webp
json_schemas:
- name: GetAgentsAgentidResponse
  property_count: 4
  slug: lyzr-get-agents-agentid-response
- name: GetTranscriptsAgentAgentidStatsResponse
  property_count: 4
  slug: lyzr-get-transcripts-agent-agentid-stats-response
- name: PostAgentsRequest
  property_count: 39
  slug: lyzr-post-agents-request
- name: PostAgentsResponse
  property_count: 8
  slug: lyzr-post-agents-response
- name: PostV3AgentsRequest
  property_count: 27
  slug: lyzr-post-v3-agents-request
- name: PostV3InferenceChatRequest
  property_count: 8
  slug: lyzr-post-v3-inference-chat-request
jsonld:
- class_count: 20
  name: Lyzr Context
  property_count: 93
  slug: lyzr-context
layout: provider
modified: '2026-12-06'
name: Lyzr
nav: Providers
network: true
overview: 'Lyzr is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Private Infrastructure, Enterprise, and Governance.


  The Lyzr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lyzr''s developer surface includes getting-started guide, documentation, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: Lyzr Plans Pricing
  plan_count: 10
  slug: lyzr-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Lyzr API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: lyzr-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.48
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 30.7
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lyzr Domain Security
  slug: lyzr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Lyzr Trust Center
  slug: lyzr-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: lyzr
tags:
- Company
- Artificial Intelligence
- Private Infrastructure
- Enterprise
- Governance
website: https://www.lyzr.ai
---
