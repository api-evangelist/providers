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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 34.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Groundtruth API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Groundtruth API
  slug: groundtruthhq-tech-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/groundtruthhq-tech/capabilities/groundtruthhq-tech-capability-edges.yml
  title: Groundtruth Business Capability Map
  type: CapabilityMap
  url: capabilities/groundtruthhq-tech-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/groundtruthhq-tech/plans/groundtruthhq-tech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groundtruthhq-tech-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/groundtruthhq-tech/rules/groundtruthhq-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/groundtruthhq-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/groundtruthhq-tech/json-ld/groundtruthhq-tech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/groundtruthhq-tech-context.jsonld
- group: design
  href: https://artifacts.apis.io/groundtruthhq-tech/vocabulary/groundtruthhq-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/groundtruthhq-tech-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/groundtruthhq-tech/data-model/groundtruthhq-tech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/groundtruthhq-tech-data-model.yml
- group: operate
  href: https://artifacts.apis.io/groundtruthhq-tech/changelog/groundtruthhq-tech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/groundtruthhq-tech-changelog.yml
- group: design
  href: https://artifacts.apis.io/groundtruthhq-tech/conformance/groundtruthhq-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groundtruthhq-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groundtruthhq-tech/llms/groundtruthhq-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groundtruthhq-tech-llms.txt
- group: agent
  href: https://artifacts.apis.io/groundtruthhq-tech/well-known/groundtruthhq-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/groundtruthhq-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/groundtruthhq-tech/hosts/groundtruthhq-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groundtruthhq-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/groundtruthhq-tech/vendors/groundtruthhq-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/groundtruthhq-tech-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groundtruthhq.tech/privacy
- group: start
  title: ''
  type: Login
  url: https://groundtruthhq.tech/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://groundtruthhq.tech/changelog
- group: auth
  href: https://artifacts.apis.io/groundtruthhq-tech/security/groundtruthhq-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groundtruthhq-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groundtruthhq.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://groundtruthhq.tech/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://groundtruthhq.tech/pricing
- group: company
  title: ''
  type: Blog
  url: https://groundtruthhq.tech/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groundtruthhq.tech/terms
coverage:
  checked: '2026-11-10'
  detail: Docs page at https://groundtruthhq.tech/docs returns a JavaScript‑rendered HTML shell, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://groundtruthhq.tech/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Groundtruth (groundtruthhq.tech) is a company wiki and knowledge base built for AI. Your team writes pages, decisions and records, and AI assistants like Claude, ChatGPT and Gemini query them over MCP with answers that cite their source. It offers a free beta, with paid plans planned per person, and integrates with Claude, ChatGPT, Gemini, and Chrome extensions. The platform provides a queryable company knowledge base, policy management, and agent store for AI workflows.
json_schemas:
- name: GetApiV1AskResponse
  property_count: 2
  slug: groundtruthhq-tech-get-api-v1-ask-response
- name: GetApiV1QueryRecordsResponse
  property_count: 1
  slug: groundtruthhq-tech-get-api-v1-query-records-response
- name: PostApiV1AskRequest
  property_count: 1
  slug: groundtruthhq-tech-post-api-v1-ask-request
- name: PostApiV1QueryRecordsRequest
  property_count: 4
  slug: groundtruthhq-tech-post-api-v1-query-records-request
jsonld:
- class_count: 4
  name: Groundtruthhq Tech Context
  property_count: 8
  slug: groundtruthhq-tech-context
layout: provider
modified: '2026-11-10'
name: Groundtruth
nav: Providers
network: true
overview: 'Groundtruth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Base, Artificial Intelligence, Company Wiki, Free Beta, and Collaboration.


  The Groundtruth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Groundtruth''s developer surface includes changelog, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Groundtruth Plans Pricing
  plan_count: 4
  slug: groundtruthhq-tech-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Groundtruth API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: groundtruthhq-tech-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 30.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.49
  coverage:
    artifact_dirs: 23
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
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
screenshot: https://apis.io/screenshots/groundtruthhq-tech/groundtruthhq-tech-2026-12-08T213411.png
security:
- kind: domain-security
  name: Groundtruth Domain Security
  slug: groundtruthhq-tech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: groundtruthhq-tech
tags:
- Knowledge Base
- Artificial Intelligence
- Company Wiki
- Free Beta
- Collaboration
website: https://groundtruthhq.tech/
---
