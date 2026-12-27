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
    cli: quarter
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
    openapi_examples: partial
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
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Pixly Agentic Access
  operation_count: 31
  slug: pixly-app-agentic-access
  summary_line: 31 operations · 26 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pixly.app
  baseurl_source: declared
  description: The Account API from Pixly — 2 operation(s) for account.
  name: Pixly Account API
  slug: pixly-app-account-api
- baseURL: https://pixly.app
  baseurl_source: declared
  description: Status and results
  name: Pixly Jobs API
  slug: pixly-app-jobs-api
- baseURL: https://pixly.app
  baseurl_source: declared
  description: Generation tools — each spends credits
  name: Pixly Tools API
  slug: pixly-app-tools-api
- baseURL: https://pixly.app
  baseurl_source: declared
  description: Only needed for local files with no URL
  name: Pixly Uploads API
  slug: pixly-app-uploads-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/pixly-app/capabilities/pixly-app-capability-edges.yml
  title: Pixly Business Capability Map
  type: CapabilityMap
  url: capabilities/pixly-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pixly-app/agentic-access/pixly-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixly-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pixly-app/plans/pixly-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixly-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pixly-app/rules/pixly-app-rules.yml
  title: ''
  type: Spectral
  url: rules/pixly-app-rules.yml
- group: design
  href: https://artifacts.apis.io/pixly-app/json-ld/pixly-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixly-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixly-app/vocabulary/pixly-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixly-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pixly-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pixly-app/data-model/pixly-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixly-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/pixly-app/cli/pixly-app-cli.yml
  title: ''
  type: CLI
  url: cli/pixly-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/pixly-app/changelog/pixly-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pixly-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/pixly-app/conventions/pixly-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pixly-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/pixly-app/conventions/pixly-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pixly-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/pixly-app/errors/pixly-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pixly-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pixly-app/conformance/pixly-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixly-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixly-app/llms/pixly-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixly-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixly-app/well-known/pixly-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixly-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixly-app/hosts/pixly-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixly-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixly-app/vendors/pixly-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixly-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/pixly-app/packages/pixly-app-packages.yml
  title: ''
  type: SDKs
  url: packages/pixly-app-packages.yml
- group: build
  href: https://artifacts.apis.io/pixly-app/packages/pixly-app-packages.yml
  title: ''
  type: Packages
  url: packages/pixly-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixly.app/terms
- group: operate
  title: ''
  type: Support
  url: https://pixly.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixly.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pixly.app/pricing
- group: start
  title: ''
  type: Login
  url: https://pixly.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://pixly.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://pixly.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://pixly.app/docs
- group: auth
  href: https://artifacts.apis.io/pixly-app/scopes/pixly-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pixly-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pixly-app/authentication/pixly-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixly-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pixly-app/security/pixly-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixly-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixly.app/
created: '2026-11-21'
description: Pixly provides AI‑powered interior design, virtual staging, and real‑estate media tools. Users can generate floor plans, 3D models, property‑line maps, drone video overlays, and photo enhancements such as sky replacement, lawn greening, and HD upscaling. The platform offers subscription plans for agents and teams, integrates with ChatGPT and Claude, and exposes a REST API for developers to embed its capabilities into custom applications.
image: https://pixly.app/og/3f12c461046d791c/eyJoIjoiUGl4bHkuYXBwIiwicyI6Ik1hcmtldCBhbnkgcHJvcGVydHkgaW4gbWludXRlcy4iLCJ1IjoicGl4bHkuYXBwLyIsInAiOiIvbGFuZGluZy9zdGFnaW5nL29nLXBhbmVscy9zdGFnaW5nLmpwZyIsImIiOjEsInQiOiJWaXJ0dWFsIHN0YWdpbmcsIHZpZGVvIHRvdXJzIGFuZCBmbG9vciBwbGFucyBmcm9tIHRoZSBwaG90b3MgeW91IGFscmVhZHkgaGF2ZS4iLCJ2IjoyfQ.jpg
json_schemas:
- name: Account
  property_count: 4
  slug: pixly-app-account
- name: Job
  property_count: 10
  slug: pixly-app-job
jsonld:
- class_count: 3
  name: Pixly App Context
  property_count: 14
  slug: pixly-app-context
layout: provider
modified: '2026-11-21'
name: Pixly
nav: Providers
network: true
overview: 'Pixly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Jobs API, Tools API, and 1 more. Tagged areas include Virtual Staging, Real Estate, AI Design, Floor Plan Software, and Video Tours.


  The Pixly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixly''s developer surface includes CLI, changelog, support, pricing, engineering blog, API reference, authentication, and 25 more developer resources.'
plans:
- name: Pixly Plans Pricing
  plan_count: 4
  slug: pixly-app-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Pixly API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 4
    warn: 2
  slug: pixly-app-rules
scopes:
- name: Pixly Scopes
  scope_count: 1
  slug: pixly-app-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.42
  coverage:
    artifact_dirs: 28
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pixly Authentication
  slug: pixly-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pixly Domain Security
  slug: pixly-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pixly-app-main
  slug: pixly-app-main
  url: https://artifacts.apis.io/pixly-app/skills/pixly-app-main.md
slug: pixly-app
tags:
- Virtual Staging
- Real Estate
- AI Design
- Floor Plan Software
- Video Tours
- Property Lines
- Real Estate Marketing
website: https://pixly.app/
---
