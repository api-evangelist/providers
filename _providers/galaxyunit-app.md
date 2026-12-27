---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Galaxy Unit Agentic Access
  operation_count: 23
  slug: galaxyunit-app-agentic-access
  summary_line: 23 operations · 7 acting
api_count: 1
apis:
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Actions API from Galaxy Unit — 1 operation(s) for actions.
  name: Galaxy Unit Actions API
  slug: galaxyunit-app-actions-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Business API from Galaxy Unit — 2 operation(s) for business.
  name: Galaxy Unit Business API
  slug: galaxyunit-app-business-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Contacts API from Galaxy Unit — 2 operation(s) for contacts.
  name: Galaxy Unit Contacts API
  slug: galaxyunit-app-contacts-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Estimate API from Galaxy Unit — 1 operation(s) for estimate.
  name: Galaxy Unit Estimate API
  slug: galaxyunit-app-estimate-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Events API from Galaxy Unit — 1 operation(s) for events.
  name: Galaxy Unit Events API
  slug: galaxyunit-app-events-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Expenses API from Galaxy Unit — 2 operation(s) for expenses.
  name: Galaxy Unit Expenses API
  slug: galaxyunit-app-expenses-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Invoices API from Galaxy Unit — 2 operation(s) for invoices.
  name: Galaxy Unit Invoices API
  slug: galaxyunit-app-invoices-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Jobs API from Galaxy Unit — 2 operation(s) for jobs.
  name: Galaxy Unit Jobs API
  slug: galaxyunit-app-jobs-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Me API from Galaxy Unit — 1 operation(s) for me.
  name: Galaxy Unit Me API
  slug: galaxyunit-app-me-api
- baseURL: https://app.galaxyunit.app
  baseurl_source: declared
  description: The Quotes API from Galaxy Unit — 2 operation(s) for quotes.
  name: Galaxy Unit Quotes API
  slug: galaxyunit-app-quotes-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/galaxyunit-app/capabilities/galaxyunit-app-capability-edges.yml
  title: Galaxy Unit Business Capability Map
  type: CapabilityMap
  url: capabilities/galaxyunit-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/galaxyunit-app/agentic-access/galaxyunit-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/galaxyunit-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/galaxyunit-app/plans/galaxyunit-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/galaxyunit-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/rules/galaxyunit-app-rules.yml
  title: ''
  type: Spectral
  url: rules/galaxyunit-app-rules.yml
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/json-ld/galaxyunit-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/galaxyunit-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/vocabulary/galaxyunit-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/galaxyunit-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/galaxyunit-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/data-model/galaxyunit-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/galaxyunit-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/conventions/galaxyunit-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/galaxyunit-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/conventions/galaxyunit-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/galaxyunit-app-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://galaxyunit.app/legal/acceptable-use
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/errors/galaxyunit-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/galaxyunit-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/galaxyunit-app/conformance/galaxyunit-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/galaxyunit-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/galaxyunit-app/llms/galaxyunit-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galaxyunit-app-llms.txt
- group: other
  href: https://artifacts.apis.io/galaxyunit-app/a2a/galaxyunit-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/galaxyunit-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/galaxyunit-app/well-known/galaxyunit-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/galaxyunit-app-security.txt
- group: auth
  href: https://artifacts.apis.io/galaxyunit-app/well-known/galaxyunit-app-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/galaxyunit-app-app-security.txt
- group: agent
  href: https://artifacts.apis.io/galaxyunit-app/well-known/galaxyunit-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/galaxyunit-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/galaxyunit-app/hosts/galaxyunit-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/galaxyunit-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/galaxyunit-app/vendors/galaxyunit-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/galaxyunit-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://galaxyunit.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galaxyunit.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://galaxyunit.app/pricing
- group: start
  title: ''
  type: Login
  url: https://galaxyunit.app/login
- group: auth
  href: https://artifacts.apis.io/galaxyunit-app/authentication/galaxyunit-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/galaxyunit-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/galaxyunit-app/security/galaxyunit-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/galaxyunit-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/galaxyunit-app/security/galaxyunit-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galaxyunit-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://galaxyunit.app/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://galaxyunit.app/openapi.json
  - status: null
    url: https://app.galaxyunit.app/openapi.json
  - status: 401
    url: https://galaxyunit.app/api/mcp
  - status: 401
    url: https://app.galaxyunit.app/api/mcp
  - status: 200
    url: https://galaxyunit.app/
  reason: partner-login
  state: gated
created: '2026-11-09'
description: Galaxy Unit provides an integrated Business Operating System for service businesses, connecting customers, jobs, teams, money, paperwork and AI into a single platform. It offers tools such as Galaxy Copilot, AI Receipt Scanner, job costing, CRM, scheduling, and invoicing, enabling streamlined operations and enhanced productivity for service-oriented companies.
image: https://galaxyunit.app/marketing/og/en/home.jpg
json_schemas:
- name: ActionStatus
  property_count: 9
  slug: galaxyunit-app-action-status
- name: PendingAction
  property_count: 5
  slug: galaxyunit-app-pending-action
jsonld:
- class_count: 2
  name: Galaxyunit App Context
  property_count: 12
  slug: galaxyunit-app-context
layout: provider
modified: '2026-11-09'
name: Galaxy Unit
nav: Providers
network: true
overview: 'Galaxy Unit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Actions API, Business API, Contacts API, and 7 more. Tagged areas include Business, Software-as-a-Service, Service Industry, and Artificial Intelligence.


  The Galaxy Unit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Galaxy Unit''s developer surface includes pricing, authentication, and 26 more developer resources.'
plans:
- name: Galaxy Unit Plans Pricing
  plan_count: 5
  slug: galaxyunit-app-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Galaxy Unit API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 1
  slug: galaxyunit-app-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.03
  coverage:
    artifact_dirs: 24
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 13.4
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/galaxyunit-app/galaxyunit-app-2026-12-08T211305.png
security:
- kind: authentication
  name: Galaxy Unit Authentication
  slug: galaxyunit-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Galaxy Unit Domain Security
  slug: galaxyunit-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Galaxy Unit Vulnerability Disclosure
  slug: galaxyunit-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: galaxyunit-app-create-contact
  slug: galaxyunit-app-create-contact
  url: https://artifacts.apis.io/galaxyunit-app/skills/galaxyunit-app-create-contact.md
slug: galaxyunit-app
tags:
- Business
- Software-as-a-Service
- Service Industry
- Artificial Intelligence
website: https://galaxyunit.app/
---
