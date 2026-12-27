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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 34.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Quickchat AI platform as documented in the API reference.
  name: Quickchat AI API
  slug: quickchat-ai-api-2
- baseURL: https://app.quickchat.ai
  baseurl_source: declared
  description: 'Quickchat AI API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Quickchat AI API
  slug: quickchat-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/quickchat-ai/plans/quickchat-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quickchat-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quickchat-ai/rules/quickchat-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/quickchat-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/quickchat-ai/json-ld/quickchat-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quickchat-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/quickchat-ai/vocabulary/quickchat-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quickchat-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quickchat-ai/data-model/quickchat-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quickchat-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/quickchat-ai/conformance/quickchat-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quickchat-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quickchat-ai/llms/quickchat-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quickchat-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/quickchat-ai/well-known/quickchat-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quickchat-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quickchat-ai/hosts/quickchat-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quickchat-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/quickchat-ai/vendors/quickchat-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quickchat-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quickchat.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quickchat.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quickchatai
- group: operate
  title: ''
  type: ChangeLog
  url: https://quickchat.ai/releases
- group: start
  title: ''
  type: SignUp
  url: https://app.quickchat.ai/register
- group: auth
  href: https://artifacts.apis.io/quickchat-ai/security/quickchat-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quickchat-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quickchat.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://quickchat.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://quickchat.ai/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://quickchat.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://quickchat.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://quickchat.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quickchat.ai
- group: commercial
  title: ''
  type: Legal
  url: https://quickchat.ai/legal
coverage:
  checked: '2026-11-22'
  detail: Provider's docs are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or gRPC spec was found despite probing known locations.
  evidence:
  - status: 200
    url: https://app.quickchat.ai/.well-known/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Quickchat AI provides an AI agent platform that automates customer support, sales, e‑commerce, and internal help‑desk interactions. The service integrates with websites, messaging apps, and popular help‑desk tools, offering AI‑driven conversations that can resolve tickets, qualify leads, and retrieve information while keeping data secure and compliant. Plans range from a free tier to enterprise pricing, with usage‑based billing for resolved conversations.
image: https://quickchat.ai/img/meta-card.jpg
json_schemas:
- name: PostChatRequest
  property_count: 1
  slug: quickchat-ai-post-chat-request
jsonld:
- class_count: 1
  name: Quickchat Ai Context
  property_count: 1
  slug: quickchat-ai-context
layout: provider
modified: '2026-11-22'
name: Quickchat AI
nav: Providers
network: true
overview: 'Quickchat AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, Sales, E-Commerce, and Help Desk.


  The Quickchat AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quickchat AI''s developer surface includes changelog, signup flow, documentation, API reference, getting-started guide, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Quickchat AI Plans Pricing
  plan_count: 7
  slug: quickchat-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Quickchat AI API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: quickchat-ai-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 38.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quickchat AI Domain Security
  slug: quickchat-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: quickchat-ai
tags:
- Artificial Intelligence
- Customer Service
- Sales
- E-Commerce
- Help Desk
- Company
website: https://quickchat.ai/
---
