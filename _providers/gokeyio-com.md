---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Keyio API as documented publicly: 67 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Keyio API
  slug: gokeyio-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/gokeyio-com/plans/gokeyio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gokeyio-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gokeyio-com/rules/gokeyio-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gokeyio-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gokeyio-com/json-ld/gokeyio-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gokeyio-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gokeyio-com/vocabulary/gokeyio-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gokeyio-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gokeyio-com/data-model/gokeyio-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gokeyio-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/gokeyio-com/changelog/gokeyio-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gokeyio-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gokeyio-com/security/gokeyio-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gokeyio-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gokeyio-com/conformance/gokeyio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gokeyio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gokeyio-com/llms/gokeyio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gokeyio-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/gokeyio-com/well-known/gokeyio-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gokeyio-com-security.txt
- group: agent
  href: https://artifacts.apis.io/gokeyio-com/well-known/gokeyio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gokeyio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gokeyio-com/hosts/gokeyio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gokeyio-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gokeyio.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://gokeyio.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gokeyio.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://gokeyio.com/help/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gokeyio.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://gokeyio.com/changelog
- group: auth
  href: https://artifacts.apis.io/gokeyio-com/security/gokeyio-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gokeyio-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gokeyio-com/security/gokeyio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gokeyio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gokeyio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gokeyio.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://gokeyio.com/precios
- group: operate
  title: ''
  type: Support
  url: https://gokeyio.com/help
- group: start
  title: ''
  type: SignUp
  url: https://gokeyio.com/register
coverage:
  checked: '2026-11-10'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://gokeyio.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Keyio provides a platform for managing short‑term rentals, long‑term stays and property sales. It offers tools for reservations, contract signing, payments and tenant management, targeting landlords and property managers in Spanish‑speaking markets. The service includes a free 30‑day trial and integrates with Stripe and Google services for analytics and payments.
image: https://gokeyio.com/og/es
json_schemas:
- name: PatchPropertiesIdRequest
  property_count: 30
  slug: gokeyio-com-patch-properties-id-request
- name: PatchRentalsIdRequest
  property_count: 28
  slug: gokeyio-com-patch-rentals-id-request
- name: PostExpensesRequest
  property_count: 24
  slug: gokeyio-com-post-expenses-request
- name: PostMaintenanceRequest
  property_count: 12
  slug: gokeyio-com-post-maintenance-request
- name: PostPropertiesRequest
  property_count: 30
  slug: gokeyio-com-post-properties-request
- name: PostRentalsRequest
  property_count: 28
  slug: gokeyio-com-post-rentals-request
jsonld:
- class_count: 77
  name: Gokeyio Com Context
  property_count: 143
  slug: gokeyio-com-context
layout: provider
modified: '2026-11-10'
name: Keyio
nav: Providers
network: true
overview: 'Keyio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property Management, Short-Term Rental, Long-term Stays, Real Estate, and Software-as-a-Service.


  The Keyio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keyio''s developer surface includes changelog, getting-started guide, documentation, pricing, support, signup flow, and 19 more developer resources.'
plans:
- name: Keyio Plans Pricing
  plan_count: 5
  slug: gokeyio-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Keyio API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 3
  slug: gokeyio-com-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 43.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.81
  coverage:
    artifact_dirs: 18
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gokeyio-com/gokeyio-com-2026-12-08T212741.png
security:
- kind: domain-security
  name: Keyio Domain Security
  slug: gokeyio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keyio Vulnerability Disclosure
  slug: gokeyio-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gokeyio-com
tags:
- Property Management
- Short-Term Rental
- Long-term Stays
- Real Estate
- Software-as-a-Service
website: https://gokeyio.com/
---
