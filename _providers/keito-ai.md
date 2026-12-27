---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for Keito time tracking and invoicing platform
  name: Keito API
  slug: api
- baseURL: https://app.keito.ai
  baseurl_source: declared
  description: 'Keito API as documented publicly: 103 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Keito API
  slug: keito-ai-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/keito-ai/capabilities/keito-ai-capability-edges.yml
  title: Keito Business Capability Map
  type: CapabilityMap
  url: capabilities/keito-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/keito-ai/plans/keito-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keito-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keito-ai/rules/keito-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/keito-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/keito-ai/json-ld/keito-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keito-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/keito-ai/vocabulary/keito-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keito-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keito-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/keito-ai/data-model/keito-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keito-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/keito-ai/cli/keito-ai-cli.yml
  title: ''
  type: CLI
  url: cli/keito-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/keito-ai/conventions/keito-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/keito-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/keito-ai/conventions/keito-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keito-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/keito-ai/authentication/keito-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keito-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/keito-ai/conformance/keito-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keito-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keito-ai/llms/keito-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keito-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/keito-ai/well-known/keito-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keito-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/keito-ai/hosts/keito-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keito-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/keito-ai/vendors/keito-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keito-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/keito-ai/packages/keito-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/keito-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/keito-ai/packages/keito-ai-packages.yml
  title: ''
  type: Packages
  url: packages/keito-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keito.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.keito.ai/signup
- group: auth
  title: ''
  type: Security
  url: https://keito.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keito.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keito.ai/pricing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/osodevops
- group: docs
  title: ''
  type: Documentation
  url: https://keito.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://keito.ai/docs/changelog/changelog
- group: company
  title: ''
  type: Blog
  url: https://keito.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://keito.ai/docs/getting-started/setting-up-your-account
- group: docs
  title: ''
  type: APIReference
  url: https://keito.ai/docs/api-reference/make/
- group: auth
  href: https://artifacts.apis.io/keito-ai/security/keito-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keito-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keito.ai/
coverage:
  checked: '2026-11-13'
  detail: Documentation is HTML without a published OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://keito.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Keito is an AI‑enhanced time tracking and invoicing platform for professional services, built by OSO, a London‑based software engineering company. It offers transparent pricing, integrations with Xero and Stripe, and a public API for agents to log time and expenses. The service emphasizes simplicity, fairness, and robust infrastructure.
image: https://keito.ai/share-logo.png
json_schemas:
- name: GetApiV2ExpensesIdResponse
  property_count: 7
  slug: keito-ai-get-api-v2-expenses-id-response
- name: GetApiV2ReportsProjectBudgetResponse
  property_count: 8
  slug: keito-ai-get-api-v2-reports-project-budget-response
- name: GetApiV2ReportsTimeProjectsResponse
  property_count: 9
  slug: keito-ai-get-api-v2-reports-time-projects-response
- name: GetApiV2ReportsUninvoicedResponse
  property_count: 8
  slug: keito-ai-get-api-v2-reports-uninvoiced-response
- name: GetApiV2UsersResponse
  property_count: 6
  slug: keito-ai-get-api-v2-users-response
- name: PatchApiV2ExpensesIdRequest
  property_count: 13
  slug: keito-ai-patch-api-v2-expenses-id-request
jsonld:
- class_count: 55
  name: Keito Ai Context
  property_count: 115
  slug: keito-ai-context
layout: provider
modified: '2026-11-13'
name: Keito
nav: Providers
network: true
overview: 'Keito is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Invoicing, Professional Services, Artificial Intelligence, and London.


  The Keito catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keito''s developer surface includes CLI, authentication, signup flow, pricing, documentation, changelog, engineering blog, and 24 more developer resources.'
plans:
- name: Keito Plans Pricing
  plan_count: 5
  slug: keito-ai-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Keito API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: keito-ai-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 43.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 64.4
    discoverability: 64.3
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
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
  previous_composite: 44.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keito-ai/keito-ai-2026-12-08T222607.png
security:
- kind: authentication
  name: Keito Authentication
  slug: keito-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Keito Domain Security
  slug: keito-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keito-ai
tags:
- Time Tracking
- Invoicing
- Professional Services
- Artificial Intelligence
- London
website: https://keito.ai/
---
