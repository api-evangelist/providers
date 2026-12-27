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
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 3
  name: Rodz Agentic Access
  operation_count: 121
  slug: rodz-io-agentic-access
  summary_line: 121 operations · 73 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rodz.io
  baseurl_source: declared
  description: The Account Management API from Rodz — 9 operation(s) for account management.
  name: Rodz Account Management API
  slug: rodz-io-account-management-api
- baseURL: https://api.rodz.io
  baseurl_source: declared
  description: The Enrichment API from Rodz — 25 operation(s) for enrichment.
  name: Rodz Enrichment API
  slug: rodz-io-enrichment-api
- baseURL: https://api.rodz.io
  baseurl_source: declared
  description: The Feedback API from Rodz — 1 operation(s) for feedback.
  name: Rodz Feedback API
  slug: rodz-io-feedback-api
- baseURL: https://api.rodz.io
  baseurl_source: declared
  description: The Signals API from Rodz — 70 operation(s) for signals.
  name: Rodz Signals API
  slug: rodz-io-signals-api
- baseURL: https://api.rodz.io
  baseurl_source: declared
  description: The Watchlists API from Rodz — 9 operation(s) for watchlists.
  name: Rodz Watchlists API
  slug: rodz-io-watchlists-api
artifact_total: 19
asyncapis:
- description: ''
  name: Rodz Io Webhooks
  slug: rodz-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rodz-io/capabilities/rodz-io-capability-edges.yml
  title: Rodz Business Capability Map
  type: CapabilityMap
  url: capabilities/rodz-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rodz-io/agentic-access/rodz-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rodz-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rodz-io/plans/rodz-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rodz-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/rules/rodz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/rodz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/json-ld/rodz-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rodz-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/rodz-io/vocabulary/rodz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rodz-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rodz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/asyncapi/rodz-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rodz-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/data-model/rodz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rodz-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/conventions/rodz-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rodz-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/conventions/rodz-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rodz-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/errors/rodz-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rodz-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rodz-io/conformance/rodz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rodz-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rodz-io/llms/rodz-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rodz-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/rodz-io/well-known/rodz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rodz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/rodz-io/hosts/rodz-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rodz-io-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.rodz.io\u003c/code\u003e.\u003c/li\u003e\n\u003cli\u003eREST
- group: docs
  title: ''
  type: APIReference
  url: https://api.rodz.io/docs
- group: auth
  href: https://artifacts.apis.io/rodz-io/authentication/rodz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rodz-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rodz-io/security/rodz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rodz-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rodz.io/
- group: company
  title: ''
  type: Blog
  url: https://www.rodz.io/en/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rodz.io/en/guides/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rodz.io/en/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rodz.io/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rodz.io/en/terms/
created: '2026-11-23'
description: Rodz provides intent‑based buying‑signal data to help software vendors, agencies, and sales teams discover the right contacts at the right time. Their platform ingests public and proprietary signals, enriches them, and makes them searchable via an API, enabling integration into CRMs and outreach tools. Rodz aims to improve lead quality and accelerate sales cycles through real‑time intent data.
image: https://www.rodz.io/images/home/og-rodz-default.webp
json_schemas:
- name: LinkedInConnectionsConfig
  property_count: 26
  slug: rodz-io-linked-in-connections-config
- name: MutualConnectionsConfig
  property_count: 29
  slug: rodz-io-mutual-connections-config
- name: PersonConnectionsConfig
  property_count: 28
  slug: rodz-io-person-connections-config
- name: PublicTendersWatchlistConfig
  property_count: 33
  slug: rodz-io-public-tenders-watchlist-config
- name: RecruitmentCampaignWatchlistConfig
  property_count: 42
  slug: rodz-io-recruitment-campaign-watchlist-config
- name: WarmIntrosConfig
  property_count: 28
  slug: rodz-io-warm-intros-config
jsonld:
- class_count: 86
  name: Rodz Io Context
  property_count: 324
  slug: rodz-io-context
layout: provider
modified: '2026-11-23'
name: Rodz
nav: Providers
network: true
overview: 'Rodz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account Management API, Enrichment API, Feedback API, and 2 more. Tagged areas include B2B, Sales, Intent Data, and Lead Enrichment.


  The Rodz catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Rodz''s developer surface includes API reference, authentication, engineering blog, documentation, pricing, and 21 more developer resources.'
plans:
- name: Rodz Plans Pricing
  plan_count: 6
  slug: rodz-io-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Rodz API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 9
  slug: rodz-io-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.0
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rodz Authentication
  slug: rodz-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rodz Domain Security
  slug: rodz-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: rodz-io-create-company-growth-signal
  slug: rodz-io-create-company-growth-signal
  url: https://artifacts.apis.io/rodz-io/skills/rodz-io-create-company-growth-signal.md
slug: rodz-io
tags:
- B2B
- Sales
- Intent Data
- Lead Enrichment
website: https://www.rodz.io/
---
