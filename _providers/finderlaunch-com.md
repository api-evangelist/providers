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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Finder Launch Agentic Access
  operation_count: 7
  slug: finderlaunch-com-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://finderlaunch.com
  baseurl_source: declared
  description: Read recent launches, submit a launch, and list your own.
  name: Finder Launch Launches API
  slug: finderlaunch-com-launches-api
- baseURL: https://finderlaunch.com
  baseurl_source: declared
  description: Search launched products and read one product.
  name: Finder Launch Products API
  slug: finderlaunch-com-products-api
- baseURL: https://finderlaunch.com
  baseurl_source: declared
  description: Product categories, and other launch platforms with their free options.
  name: Finder Launch Reference API
  slug: finderlaunch-com-reference-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/finderlaunch-com/agentic-access/finderlaunch-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finderlaunch-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/finderlaunch-com/plans/finderlaunch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finderlaunch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finderlaunch-com/rules/finderlaunch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/finderlaunch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/finderlaunch-com/json-ld/finderlaunch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finderlaunch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/finderlaunch-com/vocabulary/finderlaunch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finderlaunch-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/finderlaunch-com/data-model/finderlaunch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finderlaunch-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/finderlaunch-com/errors/finderlaunch-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finderlaunch-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finderlaunch-com/conformance/finderlaunch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finderlaunch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finderlaunch-com/llms/finderlaunch-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finderlaunch-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/finderlaunch-com/well-known/finderlaunch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finderlaunch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/finderlaunch-com/hosts/finderlaunch-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finderlaunch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/finderlaunch-com/vendors/finderlaunch-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finderlaunch-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://finderlaunch.com/categories/security
- group: company
  title: ''
  type: Newsroom
  url: https://finderlaunch.com/categories/news
- group: start
  title: ''
  type: Login
  url: https://finderlaunch.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://finderlaunch.com/changelog
- group: auth
  href: https://artifacts.apis.io/finderlaunch-com/authentication/finderlaunch-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finderlaunch-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/finderlaunch-com/security/finderlaunch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finderlaunch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finderlaunch.com
- group: docs
  title: ''
  type: Documentation
  url: https://finderlaunch.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://finderlaunch.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://finderlaunch.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://finderlaunch.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finderlaunch.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finderlaunch.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://finderlaunch.com/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://finderlaunch.com/developers
created: '2026-12-23'
description: Finder Launch is a community‑driven platform that helps makers launch and showcase their products to early adopters. It offers free product listings, premium featured launches, AI‑powered product information extraction, and tools for feedback and analytics. Users can browse categories, discover new innovations, and creators can submit launches, track engagement, and access pricing options. The service emphasizes transparency, open source love, and a supportive community for startups and developers.
image: https://finderlaunch.com/opengraph-image?ad597be664102a04
jsonld:
- class_count: 7
  name: Finderlaunch Com Context
  property_count: 36
  slug: finderlaunch-com-context
layout: provider
modified: '2026-12-23'
name: Finder Launch
nav: Providers
network: true
overview: 'Finder Launch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Launches API, Products API, and Reference API. Tagged areas include Company, Platform, Startups, Product Launch, and Community.


  The Finder Launch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finder Launch''s developer surface includes changelog, authentication, documentation, API reference, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: Finder Launch Plans Pricing
  plan_count: 2
  slug: finderlaunch-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Finder Launch API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: finderlaunch-com-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 46.5
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Finder Launch Authentication
  slug: finderlaunch-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Finder Launch Domain Security
  slug: finderlaunch-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: finderlaunch-com
tags:
- Company
- Platform
- Startups
- Product Launch
- Community
website: https://finderlaunch.com
---
