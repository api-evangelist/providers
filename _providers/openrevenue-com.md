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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: OpenRevenue Agentic Access
  operation_count: 23
  slug: openrevenue-com-agentic-access
  summary_line: 23 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.openrevenue.com
  baseurl_source: declared
  description: List and manage projects
  name: OpenRevenue Account API
  slug: openrevenue-com-account-api
- baseURL: https://api.openrevenue.com
  baseurl_source: declared
  description: Read project analytics
  name: OpenRevenue Analytics API
  slug: openrevenue-com-analytics-api
- baseURL: https://api.openrevenue.com
  baseurl_source: declared
  description: Funnel definitions and reports
  name: OpenRevenue Funnels API
  slug: openrevenue-com-funnels-api
- baseURL: https://api.openrevenue.com
  baseurl_source: declared
  description: Core Web Vitals
  name: OpenRevenue Performance API
  slug: openrevenue-com-performance-api
- baseURL: https://api.openrevenue.com
  baseurl_source: declared
  description: Visitor profiles
  name: OpenRevenue Visitors API
  slug: openrevenue-com-visitors-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/openrevenue-com/agentic-access/openrevenue-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openrevenue-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/openrevenue-com/plans/openrevenue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openrevenue-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openrevenue-com/rules/openrevenue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openrevenue-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openrevenue-com/json-ld/openrevenue-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openrevenue-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openrevenue-com/vocabulary/openrevenue-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openrevenue-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openrevenue-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openrevenue-com/data-model/openrevenue-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openrevenue-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/openrevenue-com/errors/openrevenue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openrevenue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openrevenue-com/conformance/openrevenue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openrevenue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openrevenue-com/llms/openrevenue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openrevenue-com-llms.txt
- group: other
  href: https://artifacts.apis.io/openrevenue-com/a2a/openrevenue-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openrevenue-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/openrevenue-com/well-known/openrevenue-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openrevenue-com-security.txt
- group: auth
  href: https://artifacts.apis.io/openrevenue-com/well-known/openrevenue-com-openrevenue-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openrevenue-com-openrevenue-security.txt
- group: auth
  href: https://artifacts.apis.io/openrevenue-com/well-known/openrevenue-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openrevenue-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/openrevenue-com/well-known/openrevenue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openrevenue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openrevenue-com/hosts/openrevenue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openrevenue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openrevenue-com/vendors/openrevenue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openrevenue-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/openrevenue-com/packages/openrevenue-com-packages.yml
  title: ''
  type: SDKs
  url: packages/openrevenue-com-packages.yml
- group: build
  href: https://artifacts.apis.io/openrevenue-com/packages/openrevenue-com-packages.yml
  title: ''
  type: Packages
  url: packages/openrevenue-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openrevenue.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.openrevenue.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openrevenue.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openrevenue.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.openrevenue.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://www.openrevenue.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openrevenue.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openrevenue.com/api/account-api
- group: auth
  href: https://artifacts.apis.io/openrevenue-com/authentication/openrevenue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openrevenue-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openrevenue-com/security/openrevenue-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openrevenue-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openrevenue-com/security/openrevenue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrevenue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openrevenue.com/
created: '2026-11-19'
description: OpenRevenue provides a privacy‑friendly, revenue‑first web analytics platform that attributes revenue to visits, funnels, and core web vitals in real‑time. It offers usage‑based pricing, integrates with popular marketing tools, and emphasizes cookieless tracking for product and marketing teams seeking an alternative to Google Analytics.
image: https://www.openrevenue.com/opengraph-image
json_schemas:
- name: Project
  property_count: 7
  slug: openrevenue-com-project
jsonld:
- class_count: 2
  name: Openrevenue Com Context
  property_count: 8
  slug: openrevenue-com-context
layout: provider
modified: '2026-11-19'
name: OpenRevenue
nav: Providers
network: true
overview: 'OpenRevenue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Analytics API, Funnels API, and 2 more. Tagged areas include Analytics, Web, Privacy, Revenue, and Marketing.


  The OpenRevenue catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenRevenue''s developer surface includes pricing, engineering blog, documentation, API reference, authentication, and 26 more developer resources.'
plans:
- name: OpenRevenue Plans Pricing
  plan_count: 3
  slug: openrevenue-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: OpenRevenue API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: openrevenue-com-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 43.5
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenRevenue Authentication
  slug: openrevenue-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenRevenue Domain Security
  slug: openrevenue-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenRevenue Vulnerability Disclosure
  slug: openrevenue-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openrevenue-com
tags:
- Analytics
- Web
- Privacy
- Revenue
- Marketing
- Company
website: https://www.openrevenue.com/
---
