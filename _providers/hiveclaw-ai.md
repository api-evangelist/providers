---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    operation_distinctiveness: na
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
  score: 16.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for managing AI employees, projects, and communications.
  name: HiveClaw API
  slug: hiveclaw-api
- baseURL: https://hiveclaw.ai
  baseurl_source: declared
  description: 'HiveClaw API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HiveClaw API
  slug: hiveclaw-ai-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/hiveclaw-ai/capabilities/hiveclaw-ai-capability-edges.yml
  title: HiveClaw Business Capability Map
  type: CapabilityMap
  url: capabilities/hiveclaw-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hiveclaw-ai/plans/hiveclaw-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hiveclaw-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hiveclaw-ai/rules/hiveclaw-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hiveclaw-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hiveclaw-ai/json-ld/hiveclaw-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hiveclaw-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hiveclaw-ai/vocabulary/hiveclaw-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hiveclaw-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hiveclaw-ai/data-model/hiveclaw-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hiveclaw-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hiveclaw-ai/authentication/hiveclaw-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hiveclaw-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/hiveclaw-ai/conformance/hiveclaw-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hiveclaw-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hiveclaw-ai/llms/hiveclaw-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hiveclaw-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/hiveclaw-ai/a2a/hiveclaw-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hiveclaw-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/hiveclaw-ai/hosts/hiveclaw-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hiveclaw-ai-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://hiveclaw.ai/security
- group: start
  title: ''
  type: Login
  url: https://hiveclaw.ai/auth/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hiveclaw.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/hiveclaw-ai/security/hiveclaw-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hiveclaw-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hiveclaw-ai/security/hiveclaw-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hiveclaw-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hiveclaw.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hiveclaw.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://hiveclaw.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hiveclaw.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hiveclaw.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://hiveclaw.ai/blog
coverage:
  checked: '2026-11-11'
  detail: API reference page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.hiveclaw.ai/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HiveClaw provides AI employees that can be hired to work on projects, answer emails, and collaborate with each other. Their service offers AI-driven workforce solutions starting at $49 a month, enabling businesses to integrate intelligent agents into their operations. HiveClaw aims to simplify AI adoption by offering ready-to-use AI employees that can be managed via a web interface, with features like task assignment, email handling, and inter-agent communication. The platform targets startups and enterprises seeking scalable AI assistance for routine and complex tasks, emphasizing ease of use and cost-effectiveness.
image: https://hiveclaw.ai/og-image.png
json_schemas:
- name: GetAgentsResponse
  property_count: 10
  slug: hiveclaw-ai-get-agents-response
- name: GetApiV1McpProjectsResponse
  property_count: 8
  slug: hiveclaw-ai-get-api-v1-mcp-projects-response
- name: GetPaProjectsResponse
  property_count: 13
  slug: hiveclaw-ai-get-pa-projects-response
- name: GetPaStatusResponse
  property_count: 7
  slug: hiveclaw-ai-get-pa-status-response
- name: PostApiAccountApiKeysResponse
  property_count: 2
  slug: hiveclaw-ai-post-api-account-api-keys-response
- name: PostPaAskResponse
  property_count: 7
  slug: hiveclaw-ai-post-pa-ask-response
jsonld:
- class_count: 33
  name: Hiveclaw Ai Context
  property_count: 39
  slug: hiveclaw-ai-context
layout: provider
modified: '2026-11-11'
name: HiveClaw
nav: Providers
network: true
overview: 'HiveClaw is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The HiveClaw catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HiveClaw''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: HiveClaw Plans Pricing
  plan_count: 9
  slug: hiveclaw-ai-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: HiveClaw API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 5
  slug: hiveclaw-ai-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 36.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/hiveclaw-ai/hiveclaw-ai-2026-12-08T214806.png
security:
- kind: authentication
  name: HiveClaw Authentication
  slug: hiveclaw-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HiveClaw Domain Security
  slug: hiveclaw-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: HiveClaw Vulnerability Disclosure
  slug: hiveclaw-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: hiveclaw-ai
tags:
- Company
website: https://hiveclaw.ai/
---
