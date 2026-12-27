---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Stanley Black & Decker Agentic Access
  operation_count: 12
  slug: stanley-black-and-decker-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- description: Stanley X is the innovation arm of Stanley Black & Decker that provides IoT connectivity APIs enabling smart factory solutions, equipment management, and digital manufacturing workflows. Partners inte
  name: Stanley X IoT API
  slug: stanley-x-iot-api
- baseURL: https://api.dewalt.com
  baseurl_source: spec
  description: Asset inventory and tracking operations
  name: Stanley Black & Decker Assets API
  slug: stanley-black-and-decker-assets-api
- baseURL: https://api.dewalt.com
  baseurl_source: spec
  description: Battery tracking and status operations
  name: Stanley Black & Decker Batteries API
  slug: stanley-black-and-decker-batteries-api
- baseURL: https://api.dewalt.com
  baseurl_source: spec
  description: Jobsite management operations
  name: Stanley Black & Decker Jobsites API
  slug: stanley-black-and-decker-jobsites-api
- baseURL: https://api.dewalt.com
  baseurl_source: spec
  description: Connected tool management operations
  name: Stanley Black & Decker Tools API
  slug: stanley-black-and-decker-tools-api
- baseURL: https://api.dewalt.com
  baseurl_source: spec
  description: User and team management operations
  name: Stanley Black & Decker Users API
  slug: stanley-black-and-decker-users-api
artifact_total: 26
collections:
- collection_type: open
  name: Stanley Black & Decker Tool Connect Assets API
  slug: open-stanley-black-and-decker-assets-api
- collection_type: open
  name: Stanley Black & Decker Tool Connect Assets Batteries API
  slug: open-stanley-black-and-decker-batteries-api
- collection_type: open
  name: Stanley Black & Decker Tool Connect Assets Jobsites API
  slug: open-stanley-black-and-decker-jobsites-api
- collection_type: open
  name: Stanley Black & Decker Tool Connect API
  slug: open-stanley-black-and-decker-tool-connect-api
- collection_type: open
  name: Stanley Black & Decker Tool Connect Assets Tools API
  slug: open-stanley-black-and-decker-tools-api
- collection_type: open
  name: Stanley Black & Decker Tool Connect Assets Users API
  slug: open-stanley-black-and-decker-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/stanley-black-and-decker/plans/stanley-black-and-decker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stanley-black-and-decker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stanley-black-and-decker/rate-limits/stanley-black-and-decker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stanley-black-and-decker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stanley-black-and-decker/finops/stanley-black-and-decker-finops.yml
  title: ''
  type: FinOps
  url: finops/stanley-black-and-decker-finops.yml
- group: agent
  href: https://artifacts.apis.io/stanley-black-and-decker/agentic-access/stanley-black-and-decker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stanley-black-and-decker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stanley-black-and-decker/security/stanley-black-and-decker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stanley-black-and-decker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stanley-black-and-decker/authentication/stanley-black-and-decker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stanley-black-and-decker-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.stanleyblackanddecker.com/
- group: company
  title: ''
  type: Website
  url: https://www.dewalt.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.stanley.com/
- group: start
  title: ''
  type: Portal
  url: https://sitemanager.dewalt.com/
- group: company
  title: ''
  type: Blog
  url: https://www.stanleyblackanddecker.com/news-stories
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stanleyblackanddecker.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stanleyblackanddecker.com/terms-use
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/StanleyInnovation
- group: other
  title: ''
  type: X
  url: https://x.com/SBDinnovates
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stanley-black-and-decker
created: '2024-01-01'
description: Stanley Black & Decker is a global manufacturer and marketer of hand tools, power tools, and related accessories. Through brands like DEWALT, Stanley, Craftsman, and Black+Decker, the company provides connected tool management platforms, IoT solutions, and partner integrations for jobsite productivity.
examples:
- key_count: 2
  name: Stanley Black & Decker List Tools Example
  slug: stanley-black-and-decker-list-tools-example
- key_count: 2
  name: Stanley Black & Decker Register Asset Example
  slug: stanley-black-and-decker-register-asset-example
finops:
- has_sources: true
  method: generated
  name: Stanley Black & Decker Finops
  primary_unit: ''
  service_category: IoT / Connected Hardware
  slug: stanley-black-and-decker-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stanley-black-and-decker.png
json_schemas:
- name: DEWALT Battery
  property_count: 12
  slug: stanley-black-and-decker-battery
- name: DEWALT Connected Tool
  property_count: 15
  slug: stanley-black-and-decker-tool
json_structures:
- name: Stanley Black & Decker Tool Structure
  property_count: 0
  slug: stanley-black-and-decker-tool-structure
jsonld:
- class_count: 35
  name: Stanley Black And Decker Context
  property_count: 3
  slug: stanley-black-and-decker-context
layout: provider
modified: '2026-05-19'
name: Stanley Black & Decker
nav: Providers
network: true
overview: 'Stanley Black & Decker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assets API, Batteries API, Jobsites API, and 3 more. Tagged areas include Tools, Hardware, Manufacturing, IoT, and Connected Tools.


  The Stanley Black & Decker catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stanley Black & Decker''s developer surface includes authentication, developer portal, engineering blog, and 13 more developer resources.'
plans:
- name: Stanley Black & Decker Plans Pricing
  plan_count: 1
  slug: stanley-black-and-decker-plans-pricing
press:
- date: ''
  title: 'Employee Stories: Scott G.'
  url: https://www.stanleyblackanddecker.com/careers/why-work-here/meet-our-employees/scott-g
- date: ''
  title: 'Employee Stories: Amir K.'
  url: https://www.stanleyblackanddecker.com/careers/why-work-here/meet-our-employees/amir-k
- date: ''
  title: Stanley Black & Decker Completes Sale of Consolidated ...
  url: https://www.prnewswire.com/news-releases/stanley-black--decker-completes-sale-of-consolidated-aerospace-manufacturing-business-to-howmet-aerospace-302734667.html
- date: ''
  title: VDE and Stanley Black & Decker launch strategic ...
  url: https://www.vde.com/en/press/press-releases/strategic-cooperation-vde-stanley-black-decker
- date: ''
  title: H2O.ai Empowers Stanley Black & Decker to Develop ...
  url: https://h2o.ai/company/press-media/2018/h2o-ai-empowers-stanley-black-decker-to-develop-innovative-manufacturing-processes/
random_paper: 21
rate_limits:
- limit_count: 1
  name: Stanley Black & Decker Rate Limits
  slug: stanley-black-and-decker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stanley Black & Decker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stanley-black-and-decker-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Stanley Black & Decker API Rules
  rule_count: 20
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 12
  slug: stanley-black-and-decker-rules
score:
  band: thin
  composite: 33.2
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
    base: 33.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.19
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 61.0
    developer_ergonomics: 32.6
    discoverability: 42.9
    operational_transparency: 9.5
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/stanley-black-and-decker/stanley-black-and-decker-2026-06-20T194505.png
security:
- kind: authentication
  name: Stanley Black & Decker Authentication
  slug: stanley-black-and-decker-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stanley Black & Decker Domain Security
  slug: stanley-black-and-decker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stanley-black-and-decker
tags:
- Tools
- Hardware
- Manufacturing
- IoT
- Connected Tools
- Fortune 500
website: https://www.stanleyblackanddecker.com/
---
