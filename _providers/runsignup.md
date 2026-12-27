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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: RunSignup Agentic Access
  operation_count: 21
  slug: runsignup-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 1
apis:
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Manage participant corrals for wave start events.
  name: RunSignup Corrals API
  slug: runsignup-corrals-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Manage age group and category divisions for accurate results processing.
  name: RunSignup Divisions API
  slug: runsignup-divisions-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Retrieve donation and fundraising data associated with race registrations.
  name: RunSignup Donations API
  slug: runsignup-donations-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Manage race participants including registration, editing, deletion, bib/chip assignment, and participant data retrieval.
  name: RunSignup Participants API
  slug: runsignup-participants-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: List, search, and retrieve race and event information including details, events, schedules, and registration settings.
  name: RunSignup Races API
  slug: runsignup-races-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Reference data such as countries and states used across the API.
  name: RunSignup Reference API
  slug: runsignup-reference-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Submit, import, and retrieve race results including finishing times, result sets, and full results with place and time data.
  name: RunSignup Results API
  slug: runsignup-results-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Manage teams and groups for team-based race events.
  name: RunSignup Teams API
  slug: runsignup-teams-api
- baseURL: https://runsignup.com/Rest
  baseurl_source: declared
  description: Manage user accounts and authentication for the RunSignup platform.
  name: RunSignup Users API
  slug: runsignup-users-api
artifact_total: 33
collections:
- collection_type: open
  name: RunSignup Corrals API
  slug: open-runsignup-corrals-api
- collection_type: open
  name: RunSignup Corrals Divisions API
  slug: open-runsignup-divisions-api
- collection_type: open
  name: RunSignup Corrals Donations API
  slug: open-runsignup-donations-api
- collection_type: open
  name: RunSignup Corrals Participants API
  slug: open-runsignup-participants-api
- collection_type: open
  name: RunSignup Corrals Races API
  slug: open-runsignup-races-api
- collection_type: open
  name: RunSignup Corrals Reference API
  slug: open-runsignup-reference-api
- collection_type: open
  name: RunSignup Corrals Results API
  slug: open-runsignup-results-api
- collection_type: open
  name: RunSignup Corrals Teams API
  slug: open-runsignup-teams-api
- collection_type: open
  name: RunSignup Corrals Users API
  slug: open-runsignup-users-api
- collection_type: open
  name: RunSignup API
  slug: open-runsignup
common:
- group: commercial
  href: https://artifacts.apis.io/runsignup/plans/runsignup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runsignup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/runsignup/rate-limits/runsignup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runsignup-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runsignup/finops/runsignup-finops.yml
  title: ''
  type: FinOps
  url: finops/runsignup-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://info.runsignup.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://info.runsignup.com/feed/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/RunSignUp-Team/OpenSource/issues
- group: agent
  href: https://artifacts.apis.io/runsignup/agentic-access/runsignup-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runsignup-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/runsignup/security/runsignup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runsignup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/runsignup/authentication/runsignup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runsignup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runsignup/scopes/runsignup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/runsignup-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runsignup-com
- group: company
  title: ''
  type: Website
  url: https://runsignup.com
- group: docs
  title: ''
  type: Documentation
  url: https://runsignup.com/API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RunSignUp-Team
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/RunSignUp-Team/OpenSource
- group: company
  title: ''
  type: Blog
  url: https://runsignup.blog
- group: operate
  title: ''
  type: Support
  url: https://runsignup.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://runsignup.com/pricing
created: '2025-02-06'
description: RunSignup is an all-in-one race registration and event management platform serving running events, triathlons, cycling events, and obstacle courses. Their open REST API enables race directors, timing companies, affiliates, and technology partners to integrate race registration, participant management, results posting, fundraising, volunteer management, and event analytics into their own applications. The API supports OAuth 2.0 authentication and covers 100+ endpoints across 29 categories for comprehensive event lifecycle management.
examples:
- key_count: 2
  name: RunSignup Get Races Example
  slug: runsignup-get-races-example
- key_count: 2
  name: RunSignup Post Results Example
  slug: runsignup-post-results-example
finops:
- has_sources: false
  method: generated
  name: RunSignup Finops
  primary_unit: request
  service_category: API
  slug: runsignup-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runsignup.png
json_schemas:
- name: RunSignup Race
  property_count: 19
  slug: runsignup-race
json_structures:
- name: RunSignup Race Structure
  property_count: 0
  slug: runsignup-race-structure
jsonld:
- class_count: 0
  name: Runsignup Context
  property_count: 7
  slug: runsignup-context
layout: provider
modified: '2026-10-06'
name: RunSignup
nav: Providers
network: true
overview: 'RunSignup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Corrals API, Divisions API, Donations API, and 6 more. Tagged areas include Race Registration, Event Management, Running, Sports, and Fitness.


  The RunSignup catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  RunSignup''s developer surface includes engineering blog, authentication, documentation, support, pricing, and 13 more developer resources.'
plans:
- name: RunSignup Plans Pricing
  plan_count: 3
  slug: runsignup-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: RunSignup Rate Limits
  slug: runsignup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RunSignup — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: runsignup-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: RunSignup API Rules
  rule_count: 16
  severity_counts:
    error: 6
    hint: 0
    info: 3
    warn: 7
  slug: runsignup-rules
scopes:
- name: RunSignup Scopes
  scope_count: 2
  slug: runsignup-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.92
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.4
    catalog_earned_first_party: 0.0
    catalog_gap: 52.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 64.3
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runsignup/runsignup-2026-06-20T193255.png
security:
- kind: authentication
  name: RunSignup Authentication
  slug: runsignup-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: RunSignup Domain Security
  slug: runsignup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: runsignup
tags:
- Race Registration
- Event Management
- Running
- Sports
- Fitness
- Timing
- Fundraising
website: https://runsignup.com
---
