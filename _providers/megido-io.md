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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Megido Agentic Access
  operation_count: 21
  slug: megido-io-agentic-access
  summary_line: 21 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.megido.io
  baseurl_source: declared
  description: Paid tools that reveal domains and sell profile parts
  name: Megido Domains and profiles API
  slug: megido-io-domains-and-profiles-api
- baseURL: https://api.megido.io
  baseurl_source: declared
  description: A key of your user's account through a link they open and allow, without a key
  name: Megido Keys API
  slug: megido-io-keys-api
- baseURL: https://api.megido.io
  baseurl_source: declared
  description: Paid tools that find and open niches and projects, anonymous until revealed
  name: Megido Niches and projects API
  slug: megido-io-niches-and-projects-api
- baseURL: https://api.megido.io
  baseurl_source: declared
  description: 'Free tools: what the server offers, your organization''s usage, the client guide and feedback'
  name: Megido Service API
  slug: megido-io-service-api
- baseURL: https://api.megido.io
  baseurl_source: declared
  description: Tasks for Megido's agents, for an organization with agents enabled
  name: Megido Tasks API
  slug: megido-io-tasks-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/megido-io/agentic-access/megido-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/megido-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/megido-io/plans/megido-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/megido-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/megido-io/rules/megido-io-rules.yml
  title: ''
  type: Spectral
  url: rules/megido-io-rules.yml
- group: design
  href: https://artifacts.apis.io/megido-io/json-ld/megido-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/megido-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/megido-io/vocabulary/megido-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/megido-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/megido-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/megido-io/data-model/megido-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/megido-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/megido-io/changelog/megido-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/megido-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/megido-io/conventions/megido-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/megido-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/megido-io/conventions/megido-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/megido-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/megido-io/authentication/megido-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/megido-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/megido-io/errors/megido-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/megido-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/megido-io/conformance/megido-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/megido-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/megido-io/llms/megido-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/megido-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/megido-io/well-known/megido-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/megido-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/megido-io/hosts/megido-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/megido-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/megido-io/vendors/megido-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/megido-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://megido.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://megido.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://megido.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://megido.io/docs/api/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://megido.io/docs/api/quickstart
- group: auth
  href: https://artifacts.apis.io/megido-io/security/megido-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/megido-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://megido.io/
- group: docs
  title: ''
  type: Documentation
  url: https://megido.io/docs/api
created: '2026-12-12'
description: Megido provides an MCP server and HTTP API for market research, offering a curated corpus of websites with observed revenue. It enables AI agents and developers to query niches, projects, and revenue data across 400K+ sites in over 120 countries, with free quota and paid credit packages.
image: https://megido.io/img/social-card.png
json_schemas:
- name: Country
  property_count: 0
  slug: megido-io-country
- name: GetAudienceAnswer
  property_count: 3
  slug: megido-io-get-audience-answer
- name: GetChannelsAnswer
  property_count: 3
  slug: megido-io-get-channels-answer
- name: GetKeywordsAnswer
  property_count: 3
  slug: megido-io-get-keywords-answer
- name: KeyIssued
  property_count: 3
  slug: megido-io-key-issued
- name: KeyRequest
  property_count: 6
  slug: megido-io-key-request
jsonld:
- class_count: 84
  name: Megido Io Context
  property_count: 191
  slug: megido-io-context
layout: provider
modified: '2026-12-12'
name: Megido
nav: Providers
network: true
overview: 'Megido publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Domains and profiles API, Keys API, Niches and projects API, and 2 more. Tagged areas include Market Research, Artificial Intelligence, Data, and Revenue.


  The Megido catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Megido''s developer surface includes changelog, authentication, pricing, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Megido Plans Pricing
  plan_count: 4
  slug: megido-io-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Megido API Rules
  rule_count: 67
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 11
  slug: megido-io-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.83
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Megido Authentication
  slug: megido-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Megido Domain Security
  slug: megido-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: megido-io-keys-request-and-retrieve
  slug: megido-io-keys-request-and-retrieve
  url: https://artifacts.apis.io/megido-io/skills/megido-io-keys-request-and-retrieve.md
- name: megido-io-manage-task
  slug: megido-io-manage-task
  url: https://artifacts.apis.io/megido-io/skills/megido-io-manage-task.md
- name: megido-io-niches-and-projects-get-project-details
  slug: megido-io-niches-and-projects-get-project-details
  url: https://artifacts.apis.io/megido-io/skills/megido-io-niches-and-projects-get-project-details.md
slug: megido-io
tags:
- Market Research
- Artificial Intelligence
- Data
- Revenue
website: https://megido.io/
---
