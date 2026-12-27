---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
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
    operation_distinctiveness: na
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for Nitrino AI platform providing access to conversations, agents, CRM and other features.
  name: Nitrino API
  slug: nitrino-api
- description: 'Nitrino API as documented publicly: 92 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nitrino API
  slug: nitrino-ai-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/nitrino-ai/capabilities/nitrino-ai-capability-edges.yml
  title: Nitrino Business Capability Map
  type: CapabilityMap
  url: capabilities/nitrino-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/nitrino-ai/rules/nitrino-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nitrino-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nitrino-ai/json-ld/nitrino-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nitrino-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nitrino-ai/vocabulary/nitrino-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nitrino-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nitrino-ai/data-model/nitrino-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nitrino-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nitrino-ai/changelog/nitrino-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nitrino-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/nitrino-ai/authentication/nitrino-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nitrino-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/nitrino-ai/conformance/nitrino-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nitrino-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nitrino-ai/llms/nitrino-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nitrino-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/nitrino-ai/well-known/nitrino-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nitrino-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/nitrino-ai/hosts/nitrino-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nitrino-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nitrino-ai/vendors/nitrino-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nitrino-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nitrino.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nitrino.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://nitrino.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://nitrino.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://nitrino.ai/blog
- group: auth
  href: https://artifacts.apis.io/nitrino-ai/security/nitrino-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nitrino-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nitrino.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://nitrino.ai/mcp
  - status: 200
    url: https://nitrino.ai/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: Nitrino provides an AI-powered sales assistant that automates prospecting and outreach across multiple channels including LinkedIn, email, messengers, and website chat. It helps B2B teams find target buyers, conduct research, run multi‑channel campaigns, and book meetings, handling conversations in the user’s voice. The platform reports handling over 100,000 conversations and offers features such as CRM integration, safety controls, and a developer API.
image: https://nitrino.ai/opengraph-image.png
json_schemas:
- name: PatchApiV1AgentsIdRequest
  property_count: 17
  slug: nitrino-ai-patch-api-v1-agents-id-request
- name: PostApiV1AgentsBulkRequest
  property_count: 4
  slug: nitrino-ai-post-api-v1-agents-bulk-request
- name: PostApiV1AgentsRequest
  property_count: 19
  slug: nitrino-ai-post-api-v1-agents-request
- name: PostApiV1LabelsRequest
  property_count: 7
  slug: nitrino-ai-post-api-v1-labels-request
- name: PostApiV1ProductsRequest
  property_count: 7
  slug: nitrino-ai-post-api-v1-products-request
- name: PostApiV1SourcesRequest
  property_count: 6
  slug: nitrino-ai-post-api-v1-sources-request
jsonld:
- class_count: 62
  name: Nitrino Ai Context
  property_count: 114
  slug: nitrino-ai-context
layout: provider
modified: '2026-11-19'
name: Nitrino
nav: Providers
network: true
overview: 'Nitrino is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales Automation, B2B, Multi-Channel Outreach, and CRM Integration.


  The Nitrino catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nitrino''s developer surface includes changelog, authentication, documentation, engineering blog, and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Nitrino API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: nitrino-ai-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 26.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.87
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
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
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nitrino Authentication
  slug: nitrino-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nitrino Domain Security
  slug: nitrino-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nitrino-ai
tags:
- Artificial Intelligence
- Sales Automation
- B2B
- Multi-Channel Outreach
- CRM Integration
website: https://nitrino.ai/
---
