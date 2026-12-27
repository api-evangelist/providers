---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Localize.io Agentic Access
  operation_count: 51
  slug: localize-io-agentic-access
  summary_line: 51 operations · 20 acting
api_count: 1
apis:
- baseURL: https://t.localize.io
  baseurl_source: declared
  description: The assets API from Localize.io — 10 operation(s) for assets.
  name: Localize.io Assets API
  slug: localize-io-assets-api
- baseURL: https://t.localize.io
  baseurl_source: declared
  description: The configuration API from Localize.io — 9 operation(s) for configuration.
  name: Localize.io Configuration API
  slug: localize-io-configuration-api
- baseURL: https://t.localize.io
  baseurl_source: declared
  description: The costs API from Localize.io — 6 operation(s) for costs.
  name: Localize.io Costs API
  slug: localize-io-costs-api
- baseURL: https://t.localize.io
  baseurl_source: declared
  description: The feedback API from Localize.io — 2 operation(s) for feedback.
  name: Localize.io Feedback API
  slug: localize-io-feedback-api
- baseURL: https://t.localize.io
  baseurl_source: declared
  description: The jobs API from Localize.io — 7 operation(s) for jobs.
  name: Localize.io Jobs API
  slug: localize-io-jobs-api
- baseURL: https://t.localize.io
  baseurl_source: declared
  description: The linguists API from Localize.io — 2 operation(s) for linguists.
  name: Localize.io Linguists API
  slug: localize-io-linguists-api
- baseURL: https://t.localize.io
  baseurl_source: declared
  description: The ops API from Localize.io — 1 operation(s) for ops.
  name: Localize.io Ops API
  slug: localize-io-ops-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/localize-io/agentic-access/localize-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/localize-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/localize-io/plans/localize-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localize-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/localize-io/rules/localize-io-rules.yml
  title: ''
  type: Spectral
  url: rules/localize-io-rules.yml
- group: design
  href: https://artifacts.apis.io/localize-io/json-ld/localize-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/localize-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/localize-io/vocabulary/localize-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/localize-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/localize-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/localize-io/data-model/localize-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/localize-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/localize-io/conventions/localize-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/localize-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/localize-io/conventions/localize-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/localize-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/localize-io/errors/localize-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/localize-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/localize-io/conformance/localize-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localize-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/localize-io/llms/localize-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localize-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/localize-io/mcp/localize-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/localize-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/localize-io/hosts/localize-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localize-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/localize-io/vendors/localize-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/localize-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localize.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localize.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://localize.io/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://t.localize.io/docs
- group: auth
  href: https://artifacts.apis.io/localize-io/security/localize-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localize-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localize.io/
created: '2026-11-17'
description: Localize.io, powered by Alconost, offers agentic localization with human review. Teams can run translation agents, while linguists approve and seal translations, ensuring traceability. The platform provides context-aware translation, glossary support, translation memory, and detailed logging of model usage and costs. It serves enterprises with customizable routing per language and content type, and integrates AI models for efficient multilingual content delivery.
image: https://localize.io/img/og-2026-11.png
json_schemas:
- name: JobAccepted
  property_count: 4
  slug: localize-io-job-accepted
- name: JobStatusResponse
  property_count: 14
  slug: localize-io-job-status-response
jsonld:
- class_count: 5
  name: Localize Io Context
  property_count: 20
  slug: localize-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at t.localize.io requiring an API key.
  name: Localize.io MCP Server
  slug: localize-io-mcp-yml
modified: '2026-11-17'
name: Localize.io
nav: Providers
network: true
overview: 'Localize.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Assets API, Configuration API, Costs API, and 4 more. Tagged areas include Localization, Translation API, Human Review, Translation Memory, and AI Translation.


  The Localize.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Localize.io''s developer surface includes pricing, API reference, and 19 more developer resources.'
plans:
- name: Localize.io Plans Pricing
  plan_count: 1
  slug: localize-io-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Localize.io API Rules
  rule_count: 43
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 5
  slug: localize-io-rules
score:
  band: thin
  composite: 34.6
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
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.62
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 60.2
    developer_ergonomics: 8.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 34.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/localize-io/localize-io-2026-12-08T225120.png
security:
- kind: domain-security
  name: Localize.io Domain Security
  slug: localize-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: localize-io-submit-job-and-retrieve-result
  slug: localize-io-submit-job-and-retrieve-result
  url: https://artifacts.apis.io/localize-io/skills/localize-io-submit-job-and-retrieve-result.md
- name: localize-io-upload-client-asset
  slug: localize-io-upload-client-asset
  url: https://artifacts.apis.io/localize-io/skills/localize-io-upload-client-asset.md
slug: localize-io
tags:
- Localization
- Translation API
- Human Review
- Translation Memory
- AI Translation
website: https://localize.io/
---
