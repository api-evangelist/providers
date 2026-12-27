---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Scadenzario Agentic Access
  operation_count: 14
  slug: scadenzario-app-agentic-access
  summary_line: 14 operations · 9 acting
api_count: 1
apis:
- baseURL: https://www.scadenzario.app/api/v1
  baseurl_source: declared
  description: The Deadlines API from Scadenzario — 7 operation(s) for deadlines.
  name: Scadenzario Deadlines API
  slug: scadenzario-app-deadlines-api
- baseURL: https://www.scadenzario.app/api/v1
  baseurl_source: declared
  description: The Labels API from Scadenzario — 1 operation(s) for labels.
  name: Scadenzario Labels API
  slug: scadenzario-app-labels-api
- baseURL: https://www.scadenzario.app/api/v1
  baseurl_source: declared
  description: The Me API from Scadenzario — 1 operation(s) for me.
  name: Scadenzario Me API
  slug: scadenzario-app-me-api
- baseURL: https://www.scadenzario.app/api/v1
  baseurl_source: declared
  description: The Summary API from Scadenzario — 1 operation(s) for summary.
  name: Scadenzario Summary API
  slug: scadenzario-app-summary-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/scadenzario-app/agentic-access/scadenzario-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scadenzario-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scadenzario-app/rules/scadenzario-app-rules.yml
  title: ''
  type: Spectral
  url: rules/scadenzario-app-rules.yml
- group: design
  href: https://artifacts.apis.io/scadenzario-app/json-ld/scadenzario-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scadenzario-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/scadenzario-app/vocabulary/scadenzario-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scadenzario-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scadenzario-app/data-model/scadenzario-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scadenzario-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/scadenzario-app/conventions/scadenzario-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scadenzario-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/scadenzario-app/conventions/scadenzario-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scadenzario-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/scadenzario-app/errors/scadenzario-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scadenzario-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scadenzario-app/conformance/scadenzario-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scadenzario-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scadenzario-app/llms/scadenzario-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scadenzario-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/scadenzario-app/well-known/scadenzario-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scadenzario-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/scadenzario-app/hosts/scadenzario-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scadenzario-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/scadenzario-app/vendors/scadenzario-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scadenzario-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scadenzario-app/authentication/scadenzario-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scadenzario-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scadenzario-app/security/scadenzario-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scadenzario-app-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scadenzario-app/security/scadenzario-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scadenzario-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scadenzario.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.scadenzario.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.scadenzario.app/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scadenzario.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scadenzario.app/termini
- group: company
  title: ''
  type: Blog
  url: https://www.scadenzario.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scadenzario.app/prezzi/
created: '2026-11-23'
description: Scadenzario is a free online app that helps users manage all their recurring payments, bills, and deadlines in one place. It offers features such as calendar integration, reminders, customizable labels, and the ability to sync data across devices and teams. The service supports both personal and business use, providing a free tier with unlimited local entries and a paid PRO tier with cloud sync, team collaboration, and higher limits. The platform is available via web, iOS, Android, and Windows apps, and includes guides and templates for various use cases like vehicle tax, identity documents, and condominium fees.
image: https://www.scadenzario.app/images/og-cover.png
json_schemas:
- name: CreateDeadlineInput
  property_count: 14
  slug: scadenzario-app-create-deadline-input
- name: DeadlinePage
  property_count: 3
  slug: scadenzario-app-deadline-page
- name: Deadline
  property_count: 20
  slug: scadenzario-app-deadline
- name: Error
  property_count: 1
  slug: scadenzario-app-error
- name: Summary
  property_count: 4
  slug: scadenzario-app-summary
- name: UpdateDeadlinePatch
  property_count: 12
  slug: scadenzario-app-update-deadline-patch
jsonld:
- class_count: 10
  name: Scadenzario App Context
  property_count: 37
  slug: scadenzario-app-context
layout: provider
modified: '2026-11-23'
name: Scadenzario
nav: Providers
network: true
overview: 'Scadenzario publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Deadlines API, Labels API, Me API, and 1 more. Tagged areas include Company.


  The Scadenzario catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scadenzario''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, and 18 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Scadenzario API Rules
  rule_count: 45
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 7
  slug: scadenzario-app-rules
score:
  band: thin
  composite: 38.8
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
    base: 38.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.76
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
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
  name: Scadenzario Authentication
  slug: scadenzario-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scadenzario Domain Security
  slug: scadenzario-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scadenzario-app
tags:
- Company
website: https://www.scadenzario.app/
---
