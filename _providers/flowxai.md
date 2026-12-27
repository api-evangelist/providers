---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FlowX.AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-02); not the provider's own document.
  name: FlowX.AI API
  slug: flowxai-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/flowxai/capabilities/flowxai-capability-edges.yml
  title: FlowX.AI Business Capability Map
  type: CapabilityMap
  url: capabilities/flowxai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/flowxai/rules/flowxai-rules.yml
  title: ''
  type: Spectral
  url: rules/flowxai-rules.yml
- group: design
  href: https://artifacts.apis.io/flowxai/json-ld/flowxai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flowxai-context.jsonld
- group: design
  href: https://artifacts.apis.io/flowxai/vocabulary/flowxai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowxai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flowxai/data-model/flowxai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flowxai-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.flowx.ai/trust
- group: design
  href: https://artifacts.apis.io/flowxai/conformance/flowxai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowxai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowxai/llms/flowxai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowxai-llms.txt
- group: other
  href: https://artifacts.apis.io/flowxai/a2a/flowxai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flowxai-a2a.yml
- group: other
  href: https://artifacts.apis.io/flowxai/hosts/flowxai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowxai-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowxai/vendors/flowxai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowxai-vendors.yml
- group: build
  href: https://artifacts.apis.io/flowxai/packages/flowxai-packages.yml
  title: ''
  type: SDKs
  url: packages/flowxai-packages.yml
- group: build
  href: https://artifacts.apis.io/flowxai/packages/flowxai-packages.yml
  title: ''
  type: Packages
  url: packages/flowxai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowx.ai/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.flowx.ai/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowx.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.flowx.ai/release-notes/overview
- group: company
  title: ''
  type: Blog
  url: https://www.flowx.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flowx.ai/5.9/docs/getting-started/building-your-first-proc
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flowx.ai/
- group: auth
  href: https://artifacts.apis.io/flowxai/security/flowxai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flowxai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flowxai/security/flowxai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowxai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flowx.ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.flowx.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.flowx.ai/.well-known/skills/index.json
coverage:
  checked: '2026-12-02'
  detail: Documentation is provided as markdown pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.flowx.ai/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FlowX.AI provides a multi‑agent AI platform tailored for banking, insurance, and logistics enterprises. It enables organizations to build, deploy, and manage autonomous AI agents that automate complex workflows, enforce policy compliance, and integrate with existing systems. The platform offers tools for model orchestration, data security, audit trails, and regulatory compliance, supporting use cases such as loan underwriting, claims processing, and supply‑chain tracking. FlowX.AI emphasizes enterprise‑grade security, SOC 2 and ISO 27001 certifications, and a developer-friendly ecosystem with extensive documentation and SDKs.
image: https://www.flowx.ai/opengraph-image?af60960c6117e5f6
json_schemas:
- name: GetResourceAppAppidAppVersionVersionidRtSystemRiSystemresour
  property_count: 9
  slug: flowxai-get-resource-app-appid-app-version-versionid-rt-system-ri-systemresour
- name: PatchResourceAppAppidAppVersionVersionidRtSystemIntegrationA
  property_count: 3
  slug: flowxai-patch-resource-app-appid-app-version-versionid-rt-system-integration-a
- name: PatchResourceAppAppidAppVersionVersionidRtSystemIntegrationA2
  property_count: 9
  slug: flowxai-patch-resource-app-appid-app-version-versionid-rt-system-integration-a2
- name: PatchResourceAppAppidAppVersionVersionidRtSystemRiSystemreso2
  property_count: 3
  slug: flowxai-patch-resource-app-appid-app-version-versionid-rt-system-ri-systemreso2
- name: PatchRuntimeInternalAppAppidAppVersionVersionidRtSystemInteg2
  property_count: 3
  slug: flowxai-patch-runtime-internal-app-appid-app-version-versionid-rt-system-integ2
- name: PostApiInternalCacheClearResponse
  property_count: 5
  slug: flowxai-post-api-internal-cache-clear-response
jsonld:
- class_count: 12
  name: Flowxai Context
  property_count: 23
  slug: flowxai-context
layout: provider
modified: '2026-12-01'
name: FlowX.AI
nav: Providers
network: true
overview: 'FlowX.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Banking, Insurance, and Logistics.


  The FlowX.AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlowX.AI''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: FlowX.AI API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: flowxai-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 16.6
      score: 20.6
      weight: 0.15
    base: 33.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowxai/flowxai-2026-12-08T210111.png
security:
- kind: domain-security
  name: FlowX.AI Domain Security
  slug: flowxai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FlowX.AI Trust Center
  slug: flowxai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: flowxai
tags:
- Artificial Intelligence
- Platform
- Banking
- Insurance
- Logistics
website: https://www.flowx.ai
---
