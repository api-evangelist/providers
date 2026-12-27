---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Samesake Agentic Access
  operation_count: 11
  slug: samesake-co-uk-agentic-access
  summary_line: 11 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.samesake.co.uk/v1
  baseurl_source: declared
  description: 'Send a source system''s records of people to Samesake for matching: create, update, replace, read and delete records by Samesake ID or by your own source ID, send batches, and send complete snapshots f'
  name: Samesake API
  slug: samesake-api
- description: OData version 4 JSON feed of every record's ID against its person ID (entity sets IdentityMap and PersonRedirects), read with a Basic-auth feed key, designed for Power BI and Excel.
  name: Samesake Identity Map Feed
  slug: identity-map-feed
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/samesake-co-uk/capabilities/samesake-co-uk-capability-edges.yml
  title: Samesake Business Capability Map
  type: CapabilityMap
  url: capabilities/samesake-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/samesake-co-uk/agentic-access/samesake-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/samesake-co-uk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/samesake-co-uk/rate-limits/samesake-co-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/samesake-co-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/samesake-co-uk/plans/samesake-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samesake-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/rules/samesake-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/samesake-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/json-ld/samesake-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/samesake-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/vocabulary/samesake-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/samesake-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/samesake-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/data-model/samesake-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/samesake-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/conventions/samesake-co-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/samesake-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/conventions/samesake-co-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/samesake-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/lifecycle/samesake-co-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/samesake-co-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/errors/samesake-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/samesake-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/samesake-co-uk/conformance/samesake-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samesake-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/samesake-co-uk/llms/samesake-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samesake-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/samesake-co-uk/hosts/samesake-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/samesake-co-uk-hosts.yml
- group: auth
  href: https://artifacts.apis.io/samesake-co-uk/authentication/samesake-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/samesake-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/samesake-co-uk/security/samesake-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samesake-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://samesake.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://samesake.co.uk/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://samesake.co.uk/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://samesake.co.uk/docs/quick-start/
- group: auth
  title: ''
  type: Authentication
  url: https://samesake.co.uk/docs/authentication/
- group: operate
  title: ''
  type: ChangeLog
  url: https://samesake.co.uk/docs/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://samesake.co.uk/pricing/
- group: operate
  title: ''
  type: Support
  url: https://samesake.co.uk/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://samesake.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samesake.co.uk/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.samesake.co.uk/
created: '2026-11-27'
description: Samesake is a UK-based customer matching service that finds the same person across a business's systems (CRM, billing, support). Each system is registered as a source and sends its records of people to the Samesake API with a per-source X-Api-Key; Samesake matches them in the background, routes doubtful matches to human review, and returns a stable personId per person, readable through an OData v4 identity map feed and Enterprise webhooks. Records are hosted in Azure UK South.
image: https://samesake.co.uk/apple-touch-icon.png
json_schemas:
- name: RecordInput
  property_count: 10
  slug: samesake-co-uk-record-input
- name: RecordReplacement
  property_count: 9
  slug: samesake-co-uk-record-replacement
- name: RecordView
  property_count: 15
  slug: samesake-co-uk-record-view
- name: SnapshotCompletionResponse
  property_count: 2
  slug: samesake-co-uk-snapshot-completion-response
- name: SnapshotResponse
  property_count: 1
  slug: samesake-co-uk-snapshot-response
- name: UpsertResult
  property_count: 3
  slug: samesake-co-uk-upsert-result
jsonld:
- class_count: 13
  name: Samesake Co Uk Context
  property_count: 23
  slug: samesake-co-uk-context
layout: provider
modified: '2026-11-27'
name: Samesake
nav: Providers
network: true
overview: 'Samesake publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Identity Resolution, Customer Data, Record Matching, and Master Data Management.


  The Samesake catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Samesake''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, pricing, support, and 22 more developer resources.'
plans:
- name: Samesake Plans Pricing
  plan_count: 3
  slug: samesake-co-uk-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Samesake Rate Limits
  slug: samesake-co-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Samesake API Rules
  rule_count: 73
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 2
  slug: samesake-co-uk-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 59.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 88.1
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Samesake Authentication
  slug: samesake-co-uk-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Samesake Domain Security
  slug: samesake-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: samesake-send-snapshot
  slug: samesake-co-uk-send-snapshot
  url: https://artifacts.apis.io/samesake-co-uk/skills/samesake-co-uk-send-snapshot.md
- name: samesake-sync-records
  slug: samesake-co-uk-sync-records
  url: https://artifacts.apis.io/samesake-co-uk/skills/samesake-co-uk-sync-records.md
slug: samesake-co-uk
tags:
- Company
- Identity Resolution
- Customer Data
- Record Matching
- Master Data Management
- Data Quality
- OData
- United Kingdom
website: https://samesake.co.uk/
---
