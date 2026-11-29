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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: AppSumo Agentic Access
  operation_count: 4
  slug: appsumo-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://appsumo.com/api/v2
  baseurl_source: spec
  description: License management for AppSumo marketplace purchases
  name: AppSumo Licenses API
  slug: appsumo-licenses-api
- baseURL: https://appsumo.com/api/v2
  baseurl_source: spec
  description: Partner profile management
  name: AppSumo Profile API
  slug: appsumo-profile-api
artifact_total: 20
collections:
- collection_type: postman
  name: AppSumo Licensing Licenses API
  slug: postman-appsumo-licenses-api
- collection_type: postman
  name: AppSumo Licensing Licenses Profile API
  slug: postman-appsumo-profile-api
- collection_type: open
  name: AppSumo Licensing Licenses API
  slug: open-appsumo-licenses-api
- collection_type: open
  name: AppSumo Licensing Licenses Profile API
  slug: open-appsumo-profile-api
common:
- group: commercial
  href: https://artifacts.apis.io/appsumo/plans/appsumo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appsumo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appsumo/rate-limits/appsumo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appsumo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appsumo/finops/appsumo-finops.yml
  title: ''
  type: FinOps
  url: finops/appsumo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://appsumo.com:443/blog
- group: other
  href: https://artifacts.apis.io/appsumo/capabilities/appsumo-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/appsumo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/appsumo/overview
- group: agent
  href: https://artifacts.apis.io/appsumo/agentic-access/appsumo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appsumo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appsumo/security/appsumo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appsumo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appsumo/authentication/appsumo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appsumo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appsumo
- group: company
  title: ''
  type: Website
  url: https://appsumo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.licensing.appsumo.com/
- group: start
  title: ''
  type: Signup
  url: https://appsumo.com/sign-up/
- group: start
  title: ''
  type: Login
  url: https://appsumo.com/login/
- group: commercial
  title: ''
  type: Pricing
  url: https://appsumo.com/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.licensing.appsumo.com/api/api__getting_started.html
- group: auth
  title: ''
  type: OAuth
  url: https://docs.licensing.appsumo.com/faq/faq__oauth.html
- group: design
  title: ''
  type: Webhooks
  url: https://docs.licensing.appsumo.com/webhook/webhook__getting_started.html
- group: start
  title: ''
  type: GettingStarted
  url: https://appsumooriginals.helpscoutdocs.com/article/889-api-access-for-developers
- group: operate
  title: ''
  type: Support
  url: https://appsumo.com/help/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appsumo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appsumo.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://blog.appsumo.com/
- group: company
  title: ''
  type: PartnerProgram
  url: https://appsumo.com/partners/
- group: other
  title: ''
  type: Affiliate
  url: https://appsumo.com/affiliate/
- group: other
  title: ''
  type: X
  url: https://twitter.com/appsumo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appsumo
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/AppSumo
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/appsumo
created: '2026-03-24'
description: AppSumo Licensing API Documentation - v2.
examples:
- key_count: 7
  name: License Example
  slug: license-example
finops:
- has_sources: true
  method: derived
  name: AppSumo Finops
  primary_unit: lifetime deal
  service_category: ''
  slug: appsumo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appsumo.png
json_schemas:
- name: PartnerProfile
  property_count: 4
  slug: appsumo-partner-profile
- name: License
  property_count: 7
  slug: license
json_structures:
- name: License Structure
  property_count: 0
  slug: license-structure
jsonld:
- class_count: 10
  name: Appsumo Context
  property_count: 0
  slug: appsumo-context
layout: provider
mcp_servers:
- description: Remote MCP server at appsumo.com over HTTP.
  name: AppSumo MCP Server
  slug: appsumo
modified: '2026-10-06'
name: AppSumo
nav: Providers
network: true
overview: 'AppSumo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Licenses API and Profile API. Tagged areas include Marketplace, Software-as-a-Service, and Software Deals.


  The AppSumo catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  AppSumo''s developer surface includes engineering blog, authentication, documentation, signup flow, pricing, getting-started guide, support, and 22 more developer resources.'
plans:
- name: AppSumo Plans Pricing
  plan_count: 9
  slug: appsumo-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: AppSumo Rate Limits
  slug: appsumo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: AppSumo — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: appsumo-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: AppSumo API Rules
  rule_count: 21
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 12
  slug: appsumo-spectral-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.83
  coverage:
    artifact_dirs: 28
    catalog_earned: 59.4
    catalog_earned_first_party: 12.0
    catalog_gap: 55.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 27.3
    contract_quality: 63.2
    developer_ergonomics: 41.7
    discoverability: 45.0
    operational_transparency: 19.0
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appsumo/appsumo-2026-06-20T172331.png
security:
- kind: authentication
  name: AppSumo Authentication
  slug: appsumo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AppSumo Domain Security
  slug: appsumo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: appsumo
tags:
- Marketplace
- Software-as-a-Service
- Software Deals
website: https://appsumo.com/
---
