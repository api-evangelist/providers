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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TokCloner Agentic Access
  operation_count: 10
  slug: tokcloner-com-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.tokcloner.com
  baseurl_source: declared
  description: The Clones API from TokCloner — 2 operation(s) for clones.
  name: TokCloner Clones API
  slug: tokcloner-com-clones-api
- baseURL: https://app.tokcloner.com
  baseurl_source: declared
  description: The Credits API from TokCloner — 1 operation(s) for credits.
  name: TokCloner Credits API
  slug: tokcloner-com-credits-api
- baseURL: https://app.tokcloner.com
  baseurl_source: declared
  description: The Models API from TokCloner — 1 operation(s) for models.
  name: TokCloner Models API
  slug: tokcloner-com-models-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/tokcloner-com/agentic-access/tokcloner-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tokcloner-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tokcloner-com/plans/tokcloner-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tokcloner-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tokcloner-com/rules/tokcloner-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tokcloner-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tokcloner-com/json-ld/tokcloner-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tokcloner-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tokcloner-com/vocabulary/tokcloner-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tokcloner-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tokcloner-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tokcloner-com/data-model/tokcloner-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tokcloner-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tokcloner-com/conventions/tokcloner-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tokcloner-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tokcloner-com/conventions/tokcloner-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tokcloner-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tokcloner-com/errors/tokcloner-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tokcloner-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tokcloner-com/conformance/tokcloner-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokcloner-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokcloner-com/llms/tokcloner-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokcloner-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokcloner-com/well-known/tokcloner-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokcloner-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokcloner-com/hosts/tokcloner-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokcloner-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokcloner-com/vendors/tokcloner-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tokcloner-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tokcloner-com/authentication/tokcloner-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tokcloner-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tokcloner-com/security/tokcloner-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokcloner-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokcloner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tokcloner.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://tokcloner.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://tokcloner.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokcloner.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokcloner.com/privacy/
created: '2026-11-26'
description: TokCloner provides AI‑powered tools to clone and customize viral TikTok slideshows and Instagram carousel posts for businesses. Built by Ex Nihilo Development in Durrës, Albania, the platform offers a public API and MCP server for integration with Claude, ChatGPT and Cursor, along with a free‑tools suite, guides, formats, pricing plans, and a refund policy.
image: https://tokcloner.com/og-image.png
json_schemas:
- name: CloneCreated
  property_count: 9
  slug: tokcloner-com-clone-created
- name: CloneList
  property_count: 2
  slug: tokcloner-com-clone-list
- name: CloneRequest
  property_count: 5
  slug: tokcloner-com-clone-request
- name: CloneStatus
  property_count: 17
  slug: tokcloner-com-clone-status
- name: Credits
  property_count: 7
  slug: tokcloner-com-credits
- name: ModelCatalog
  property_count: 5
  slug: tokcloner-com-model-catalog
jsonld:
- class_count: 9
  name: Tokcloner Com Context
  property_count: 50
  slug: tokcloner-com-context
layout: provider
modified: '2026-11-26'
name: TokCloner
nav: Providers
network: true
overview: 'TokCloner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Clones API, Credits API, and Models API. Tagged areas include Artificial Intelligence, Marketing, Social Media, Automation, and Video.


  The TokCloner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TokCloner''s developer surface includes authentication, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: TokCloner Plans Pricing
  plan_count: 3
  slug: tokcloner-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: TokCloner API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: tokcloner-com-rules
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.63
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TokCloner Authentication
  slug: tokcloner-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TokCloner Domain Security
  slug: tokcloner-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: tokcloner-com-clone-and-track
  slug: tokcloner-com-clone-and-track
  url: https://artifacts.apis.io/tokcloner-com/skills/tokcloner-com-clone-and-track.md
slug: tokcloner-com
tags:
- Artificial Intelligence
- Marketing
- Social Media
- Automation
- Video
website: https://tokcloner.com/
---
