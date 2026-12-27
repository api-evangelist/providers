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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Fantasy Pundit Agentic Access
  operation_count: 7
  slug: fantasypundit-lol-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.fantasypundit.lol
  baseurl_source: declared
  description: Account-free league calendar subscription.
  name: Fantasy Pundit Calendar API
  slug: fantasypundit-lol-calendar-api
- baseURL: https://api.fantasypundit.lol
  baseurl_source: declared
  description: Canonical weekly commentary.
  name: Fantasy Pundit Commentary API
  slug: fantasypundit-lol-commentary-api
- baseURL: https://api.fantasypundit.lol
  baseurl_source: declared
  description: Service and FPL availability.
  name: Fantasy Pundit Status API
  slug: fantasypundit-lol-status-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/fantasypundit-lol/capabilities/fantasypundit-lol-capability-edges.yml
  title: Fantasy Pundit Business Capability Map
  type: CapabilityMap
  url: capabilities/fantasypundit-lol-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fantasypundit-lol/agentic-access/fantasypundit-lol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fantasypundit-lol-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fantasypundit-lol/rules/fantasypundit-lol-rules.yml
  title: ''
  type: Spectral
  url: rules/fantasypundit-lol-rules.yml
- group: design
  href: https://artifacts.apis.io/fantasypundit-lol/json-ld/fantasypundit-lol-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fantasypundit-lol-context.jsonld
- group: design
  href: https://artifacts.apis.io/fantasypundit-lol/vocabulary/fantasypundit-lol-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fantasypundit-lol-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fantasypundit-lol/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fantasypundit-lol/data-model/fantasypundit-lol-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fantasypundit-lol-data-model.yml
- group: design
  href: https://artifacts.apis.io/fantasypundit-lol/errors/fantasypundit-lol-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fantasypundit-lol-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fantasypundit-lol/conformance/fantasypundit-lol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fantasypundit-lol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fantasypundit-lol/llms/fantasypundit-lol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fantasypundit-lol-llms.txt
- group: agent
  href: https://artifacts.apis.io/fantasypundit-lol/well-known/fantasypundit-lol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fantasypundit-lol-well-known.yml
- group: other
  href: https://artifacts.apis.io/fantasypundit-lol/hosts/fantasypundit-lol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fantasypundit-lol-hosts.yml
- group: other
  href: https://artifacts.apis.io/fantasypundit-lol/vendors/fantasypundit-lol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fantasypundit-lol-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fantasypundit-lol/security/fantasypundit-lol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fantasypundit-lol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fantasypundit.lol/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fantasypundit.lol/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://fantasypundit.lol/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://fantasypundit.lol/docs/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://fantasypundit.lol/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fantasypundit.lol/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fantasypundit.lol/privacy/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fantasypundit.lol/.well-known/agent-skills/index.json
created: '2026-11-07'
description: Fantasy Pundit provides free weekly Fantasy Premier League commentary, offering sharp recaps, ruthless hindsight, and roast analyses for public mini‑leagues. It supplies an API at https://api.fantasypundit.lol for programmatic access to league commentary generation and retrieval, supporting both existing and new content creation without requiring user authentication. The service includes detailed documentation, rate‑limit information, and example use cases, aiming to enhance the fantasy football experience for enthusiasts and developers alike.
image: https://fantasypundit.lol/images/og-default.jpg
json_schemas:
- name: CommentaryJobAccepted
  property_count: 7
  slug: fantasypundit-lol-commentary-job-accepted
- name: CommentaryJob
  property_count: 11
  slug: fantasypundit-lol-commentary-job
- name: CommentaryRequest
  property_count: 1
  slug: fantasypundit-lol-commentary-request
- name: FplStatus
  property_count: 5
  slug: fantasypundit-lol-fpl-status
- name: Health
  property_count: 4
  slug: fantasypundit-lol-health
- name: ProductCapabilities
  property_count: 3
  slug: fantasypundit-lol-product-capabilities
jsonld:
- class_count: 7
  name: Fantasypundit Lol Context
  property_count: 28
  slug: fantasypundit-lol-context
layout: provider
modified: '2026-11-07'
name: Fantasy Pundit
nav: Providers
network: true
overview: 'Fantasy Pundit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calendar API, Commentary API, and Status API. Tagged areas include Data.


  The Fantasy Pundit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fantasy Pundit''s developer surface includes documentation, getting-started guide, support, and 19 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Fantasy Pundit API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 1
  slug: fantasypundit-lol-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.95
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
    contract_quality: 64.4
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.0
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Fantasy Pundit Domain Security
  slug: fantasypundit-lol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: fantasypundit-lol-commentary-job
  slug: fantasypundit-lol-commentary-job
  url: https://artifacts.apis.io/fantasypundit-lol/skills/fantasypundit-lol-commentary-job.md
slug: fantasypundit-lol
tags:
- Data
website: https://fantasypundit.lol/
---
