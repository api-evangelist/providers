---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://openapi.enginy.ai
  baseurl_source: declared
  description: 'Enginy API as documented publicly: 39 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Enginy API
  slug: enginy-ai-api
artifact_total: 12
asyncapis:
- description: ''
  name: Enginy Ai Webhooks
  slug: enginy-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/enginy-ai/capabilities/enginy-ai-capability-edges.yml
  title: Enginy Business Capability Map
  type: CapabilityMap
  url: capabilities/enginy-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/enginy-ai/rules/enginy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/enginy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/enginy-ai/json-ld/enginy-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enginy-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/enginy-ai/vocabulary/enginy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enginy-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enginy-ai/asyncapi/enginy-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/enginy-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/enginy-ai/data-model/enginy-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enginy-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/enginy-ai/authentication/enginy-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enginy-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/enginy-ai/conformance/enginy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enginy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enginy-ai/llms/enginy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enginy-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/enginy-ai/a2a/enginy-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/enginy-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/enginy-ai/well-known/enginy-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enginy-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/enginy-ai/well-known/enginy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enginy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/enginy-ai/hosts/enginy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enginy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/enginy-ai/vendors/enginy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enginy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enginy.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.enginy.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.enginy.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enginy.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enginy.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.enginy.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.enginy.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://help.enginy.ai/en/collections/9565147-start-here
- group: docs
  title: ''
  type: Documentation
  url: https://docs.enginy.ai/
- group: auth
  href: https://artifacts.apis.io/enginy-ai/security/enginy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enginy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enginy.ai/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.enginy.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.enginy.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://docs.enginy.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Enginy provides an all‑in‑one B2B sales platform that helps teams prospect, enrich contacts from over 30 data sources, and run multi‑channel outreach campaigns. The solution combines AI‑driven lead finding, enrichment, campaign management, smart inbox, and analytics in a single SaaS product, aiming to streamline the sales workflow and improve conversion rates for businesses.
image: https://www.enginy.ai/og-image.png
json_schemas:
- name: GetTasksTaskidResponse
  property_count: 10
  slug: enginy-ai-get-tasks-taskid-response
- name: PostV1ActionsRequest
  property_count: 7
  slug: enginy-ai-post-v1-actions-request
- name: PostV1AddContactGroupToCampaignResponse
  property_count: 4
  slug: enginy-ai-post-v1-add-contact-group-to-campaign-response
- name: PostV1AiVariablesAiMessagesRequest
  property_count: 7
  slug: enginy-ai-post-v1-ai-variables-ai-messages-request
- name: PostV1InboxMessagesRequest
  property_count: 4
  slug: enginy-ai-post-v1-inbox-messages-request
- name: PutV1AiPlaybookRequest
  property_count: 6
  slug: enginy-ai-put-v1-ai-playbook-request
jsonld:
- class_count: 24
  name: Enginy Ai Context
  property_count: 46
  slug: enginy-ai-context
layout: provider
modified: '2026-11-06'
name: Enginy
nav: Providers
network: true
overview: 'Enginy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Sales, Artificial Intelligence, Lead Enrichment, and Marketing.


  The Enginy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Enginy''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Enginy API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: enginy-ai-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 39.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.71
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 52.8
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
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
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Enginy Authentication
  slug: enginy-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Enginy Domain Security
  slug: enginy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enginy-ai
tags:
- B2B
- Sales
- Artificial Intelligence
- Lead Enrichment
- Marketing
website: https://enginy.ai/
---
