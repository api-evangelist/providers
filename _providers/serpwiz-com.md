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
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SerpWiz Agentic Access
  operation_count: 11
  slug: serpwiz-com-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.serpwiz.com/v1
  baseurl_source: declared
  description: The Account API from SerpWiz, for account.
  name: SerpWiz Account API
  slug: serpwiz-com-account-api
- baseURL: https://api.serpwiz.com/v1
  baseurl_source: declared
  description: The Batches API from SerpWiz, for batches.
  name: SerpWiz Batches API
  slug: serpwiz-com-batches-api
- baseURL: https://api.serpwiz.com/v1
  baseurl_source: declared
  description: The Google API from SerpWiz, for google.
  name: SerpWiz Google API
  slug: serpwiz-com-google-api
- baseURL: https://api.serpwiz.com/v1
  baseurl_source: declared
  description: The Rank Tracker API from SerpWiz, for rank tracker.
  name: SerpWiz Rank Tracker API
  slug: serpwiz-com-rank-tracker-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/serpwiz-com/agentic-access/serpwiz-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/serpwiz-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/serpwiz-com/plans/serpwiz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serpwiz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serpwiz-com/rules/serpwiz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/serpwiz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/serpwiz-com/json-ld/serpwiz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serpwiz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/serpwiz-com/vocabulary/serpwiz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serpwiz-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/serpwiz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/serpwiz-com/data-model/serpwiz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serpwiz-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/serpwiz-com/conventions/serpwiz-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/serpwiz-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/serpwiz-com/authentication/serpwiz-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/serpwiz-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/serpwiz-com/errors/serpwiz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/serpwiz-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/serpwiz-com/conformance/serpwiz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serpwiz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serpwiz-com/llms/serpwiz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serpwiz-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/serpwiz-com/well-known/serpwiz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serpwiz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/serpwiz-com/hosts/serpwiz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serpwiz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/serpwiz-com/vendors/serpwiz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serpwiz-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/serpwiz-com/packages/serpwiz-com-packages.yml
  title: ''
  type: SDKs
  url: packages/serpwiz-com-packages.yml
- group: build
  href: https://artifacts.apis.io/serpwiz-com/packages/serpwiz-com-packages.yml
  title: ''
  type: Packages
  url: packages/serpwiz-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serpwiz.com/terms
- group: operate
  title: ''
  type: Support
  url: https://serpwiz.com/dashboard/support/new
- group: operate
  title: ''
  type: StatusPage
  url: https://serpwiz.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://serpwiz.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serpwiz.com/privacy
- group: start
  title: ''
  type: Login
  url: https://serpwiz.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/serpwiz
- group: operate
  title: ''
  type: ChangeLog
  url: https://serpwiz.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://serpwiz.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://serpwiz.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://serpwiz.com/docs/api
- group: auth
  href: https://artifacts.apis.io/serpwiz-com/security/serpwiz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serpwiz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serpwiz.com
- group: docs
  title: ''
  type: Documentation
  url: https://serpwiz.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://serpwiz.com/pricing
created: '2026-12-13'
description: SerpWiz provides real‑time Google Search and Google Maps results via a simple JSON API. Built by veteran SaaS developers, the service returns live SERP data at a low cost of $0.15 per 1,000 queries. It offers endpoints for web search, image search, news, and map lookups, delivering structured results that can be integrated into applications, dashboards, or analytics pipelines. The platform emphasizes speed, reliability, and transparent pricing, making it suitable for developers needing up‑to‑date search information without the overhead of building their own crawlers.
image: https://serpwiz.com/assets/img/og.png
json_schemas:
- name: Account
  property_count: 3
  slug: serpwiz-com-account
- name: Batch
  property_count: 17
  slug: serpwiz-com-batch
- name: GoogleMapsResponse
  property_count: 1
  slug: serpwiz-com-google-maps-response
- name: GoogleSearchResponse
  property_count: 8
  slug: serpwiz-com-google-search-response
jsonld:
- class_count: 7
  name: Serpwiz Com Context
  property_count: 48
  slug: serpwiz-com-context
layout: provider
modified: '2026-12-13'
name: SerpWiz
nav: Providers
network: true
overview: 'SerpWiz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Batches API, Google API, and 1 more. Tagged areas include Search, Google, Real-Time, and SERP.


  The SerpWiz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SerpWiz''s developer surface includes authentication, support, sandbox, changelog, engineering blog, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: SerpWiz Plans Pricing
  plan_count: 7
  slug: serpwiz-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: SerpWiz API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: serpwiz-com-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 62.2
    discoverability: 71.4
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SerpWiz Authentication
  slug: serpwiz-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SerpWiz Domain Security
  slug: serpwiz-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: serpwiz-com-batch-workflow
  slug: serpwiz-com-batch-workflow
  url: https://artifacts.apis.io/serpwiz-com/skills/serpwiz-com-batch-workflow.md
slug: serpwiz-com
tags:
- Search
- Google
- Real-Time
- SERP
website: https://serpwiz.com
---
