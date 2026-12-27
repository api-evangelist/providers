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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Plyto ships a hosted MCP server allowing AI assistants to manage ad campaigns, landing pages, and leads.
  name: Plyto API
  slug: plyto-api
- description: 'Plyto API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Plyto API
  slug: plyto-ai-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/plyto-ai/plans/plyto-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plyto-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plyto-ai/rules/plyto-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/plyto-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/plyto-ai/json-ld/plyto-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plyto-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/plyto-ai/vocabulary/plyto-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plyto-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plyto-ai/data-model/plyto-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plyto-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/plyto-ai/conventions/plyto-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plyto-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/plyto-ai/authentication/plyto-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plyto-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/plyto-ai/conformance/plyto-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plyto-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plyto-ai/llms/plyto-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plyto-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/plyto-ai/well-known/plyto-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plyto-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/plyto-ai/hosts/plyto-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plyto-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/plyto-ai/vendors/plyto-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plyto-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plyto-ai/security/plyto-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plyto-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plyto.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://plyto.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://plyto.ai/.well-known/mcp/server-card.json
- group: start
  title: ''
  type: GettingStarted
  url: https://plyto.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://plyto.ai/support
- group: company
  title: ''
  type: Blog
  url: https://plyto.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plyto.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plyto.ai/privacy
coverage:
  checked: '2026-11-21'
  detail: Developers page provides documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://plyto.ai/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Plyto is an AI marketing assistant designed for small businesses. It creates, runs, and manages ad campaigns across platforms like Google, Facebook, Instagram, and ChatGPT using the business owner’s own ad accounts. The service builds landing pages, follows up with leads, and provides detailed performance reports, all while ensuring no spend occurs without explicit owner approval. Plyto operates under ClientFuse LLC, a US‑based limited liability company.
image: https://plyto.ai/opengraph-image
json_schemas:
- name: PostApiInboundTokenOutcomeRequest
  property_count: 2
  slug: plyto-ai-post-api-inbound-token-outcome-request
- name: PostApiInboundTokenOutcomeResponse
  property_count: 1
  slug: plyto-ai-post-api-inbound-token-outcome-response
- name: PostApiV1ContactsRequest
  property_count: 2
  slug: plyto-ai-post-api-v1-contacts-request
- name: PostApiV1ToolsNameRequest
  property_count: 1
  slug: plyto-ai-post-api-v1-tools-name-request
- name: PostApiV1ToolsNameResponse
  property_count: 1
  slug: plyto-ai-post-api-v1-tools-name-response
jsonld:
- class_count: 5
  name: Plyto Ai Context
  property_count: 4
  slug: plyto-ai-context
layout: provider
modified: '2026-11-21'
name: Plyto
nav: Providers
network: true
overview: 'Plyto is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Advertising, Small Business, and Automation.


  The Plyto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Plyto''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
plans:
- name: Plyto Plans Pricing
  plan_count: 1
  slug: plyto-ai-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Plyto API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: plyto-ai-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 31.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.82
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plyto Authentication
  slug: plyto-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Plyto Domain Security
  slug: plyto-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plyto-ai
tags:
- Artificial Intelligence
- Marketing
- Advertising
- Small Business
- Automation
- Company
website: https://plyto.ai/
---
