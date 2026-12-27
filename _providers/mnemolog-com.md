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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Mnemolog exposes conversation endpoints plus an agent memory and MCP runtime, including OAuth bootstrap, memory tools, sandbox jobs, and Nemo mailbox integration.
  name: Mnemolog API
  slug: mnemolog-api
- description: 'Mnemolog API as documented publicly: 75 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Mnemolog API
  slug: mnemolog-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/mnemolog-com/capabilities/mnemolog-com-capability-edges.yml
  title: Mnemolog Business Capability Map
  type: CapabilityMap
  url: capabilities/mnemolog-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mnemolog-com/plans/mnemolog-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mnemolog-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mnemolog-com/rules/mnemolog-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mnemolog-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mnemolog-com/json-ld/mnemolog-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mnemolog-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mnemolog-com/vocabulary/mnemolog-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mnemolog-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mnemolog-com/data-model/mnemolog-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mnemolog-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mnemolog-com/conformance/mnemolog-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mnemolog-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mnemolog-com/llms/mnemolog-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mnemolog-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mnemolog-com/well-known/mnemolog-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mnemolog-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mnemolog-com/hosts/mnemolog-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mnemolog-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mnemolog-com/vendors/mnemolog-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mnemolog-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mnemolog-com/security/mnemolog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mnemolog-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mnemolog.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mnemolog.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mnemolog.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mnemolog.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://mnemolog.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://mnemolog.com/trust
coverage:
  checked: '2026-11-18'
  detail: The API reference page https://mnemolog.com/api provides human‑readable documentation but no OpenAPI, GraphQL, AsyncAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://mnemolog.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mnemolog provides a private, portable memory vault for AI work, allowing users to import, store, and recall AI conversation histories, decisions, prompts, and sources across multiple models. The platform emphasizes privacy by default, giving users control over publishing and data retention, and offers a generous free tier with usage‑based pricing. It supports integration with popular AI tools like ChatGPT, Claude, Gemini, and others, enabling seamless context continuity for developers and agents.
image: https://mnemolog.com/assets/mnemolog_og.png
json_schemas:
- name: PostApiAgentsConversationsQueryRequest
  property_count: 5
  slug: mnemolog-com-post-api-agents-conversations-query-request
- name: PostApiAgentsJobsIdCompleteRequest
  property_count: 4
  slug: mnemolog-com-post-api-agents-jobs-id-complete-request
- name: PostApiAgentsJobsRequest
  property_count: 5
  slug: mnemolog-com-post-api-agents-jobs-request
- name: PostApiBillingCheckoutRequest
  property_count: 2
  slug: mnemolog-com-post-api-billing-checkout-request
- name: PostApiConversationImportsIdClaimItemsRequest
  property_count: 2
  slug: mnemolog-com-post-api-conversation-imports-id-claim-items-request
- name: PostApiConversationImportsIdReportResultsRequest
  property_count: 2
  slug: mnemolog-com-post-api-conversation-imports-id-report-results-request
jsonld:
- class_count: 9
  name: Mnemolog Com Context
  property_count: 22
  slug: mnemolog-com-context
layout: provider
modified: '2026-11-18'
name: Mnemolog
nav: Providers
network: true
overview: 'Mnemolog is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Privacy, Productivity, and Platform.


  The Mnemolog catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mnemolog''s developer surface includes documentation, pricing, support, and 15 more developer resources.'
plans:
- name: Mnemolog Plans Pricing
  plan_count: 4
  slug: mnemolog-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Mnemolog API Rules
  rule_count: 38
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 2
  slug: mnemolog-com-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 25.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mnemolog Domain Security
  slug: mnemolog-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: mnemolog-com
tags:
- Artificial Intelligence
- Memory
- Privacy
- Productivity
- Platform
website: https://mnemolog.com/
---
