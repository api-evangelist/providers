---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://status.zendesk.com
  baseurl_source: declared
  description: The Comunix API API from Comunix — 1 operation(s) for comunix api.
  name: Comunix Comunix API
  slug: comunix-comunix-api-api
- baseURL: https://status.zendesk.com
  baseurl_source: declared
  description: The Incidents API from Comunix — 2 operation(s) for incidents.
  name: Comunix Incidents API
  slug: comunix-incidents-api
- baseURL: https://status.zendesk.com
  baseurl_source: declared
  description: The Register API from Comunix — 1 operation(s) for register.
  name: Comunix Register API
  slug: comunix-register-api
- baseURL: https://status.zendesk.com
  baseurl_source: declared
  description: The Sunshine API from Comunix — 4 operation(s) for sunshine.
  name: Comunix Sunshine API
  slug: comunix-sunshine-api
- baseURL: https://status.zendesk.com
  baseurl_source: declared
  description: The Tickets API from Comunix — 1 operation(s) for tickets.
  name: Comunix Tickets API
  slug: comunix-tickets-api
- baseURL: https://status.zendesk.com
  baseurl_source: declared
  description: The User Profiles API from Comunix — 3 operation(s) for user profiles.
  name: Comunix User Profiles API
  slug: comunix-user-profiles-api
- baseURL: https://status.zendesk.com
  baseurl_source: declared
  description: The Users API from Comunix — 1 operation(s) for users.
  name: Comunix Users API
  slug: comunix-users-api
artifact_total: 20
common:
- group: design
  href: https://artifacts.apis.io/comunix/rules/comunix-rules.yml
  title: ''
  type: Spectral
  url: rules/comunix-rules.yml
- group: design
  href: https://artifacts.apis.io/comunix/json-ld/comunix-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comunix-context.jsonld
- group: design
  href: https://artifacts.apis.io/comunix/vocabulary/comunix-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comunix-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/comunix/data-model/comunix-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comunix-data-model.yml
- group: auth
  href: https://artifacts.apis.io/comunix/authentication/comunix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comunix-authentication.yml
- group: design
  href: https://artifacts.apis.io/comunix/conformance/comunix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comunix-conformance.yml
- group: agent
  href: https://artifacts.apis.io/comunix/llms/comunix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comunix-llms.txt
- group: other
  href: https://artifacts.apis.io/comunix/hosts/comunix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comunix-hosts.yml
- group: other
  href: https://artifacts.apis.io/comunix/vendors/comunix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/comunix-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.getcomunix.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zendesk.com/documentation/developer-tools/getting-started/getting-a-trial-or-sponsored-account-for-development/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: auth
  href: https://artifacts.apis.io/comunix/security/comunix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comunix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcomunix.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getcomunix.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getcomunix.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://getcomunixhelp.zendesk.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/comunix/terms/comunix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comunix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comunix/privacy/comunix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comunix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comunix/eligibility/comunix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comunix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comunix/ai-preferences/comunix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comunix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comunix/data-license/comunix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comunix-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://api.zendesk.com/mcp
  - status: 403
    url: https://www.getcomunix.com/mcp
  - status: 401
    url: https://getcomunixhelp.zendesk.com/mcp
  - status: 200
    url: https://www.getcomunix.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-10'
description: Comunix is a social gaming company that creates interactive live gaming experiences centered on human connection. Their flagship product, Pokerface, combines group video chat with Texas Hold’em poker, allowing players worldwide to meet, play, and socialize in real time. Founded by seasoned technology and gaming professionals, Comunix aims to reinvent online gaming by integrating innovative communication methods and fostering community.
image: https://static.wixstatic.com/media/58c529_457d7e831dcd4171af0a2b8da7947365~mv2.jpg/v1/fill/w_1200,h_630,al_c/58c529_457d7e831dcd4171af0a2b8da7947365~mv2.jpg
json_schemas:
- name: GetApiIncidentsResponse
  property_count: 8
  slug: comunix-get-api-incidents-response
- name: GetApiIncidentsResponse2
  property_count: 2
  slug: comunix-get-api-incidents-response2
- name: GetApiV2Tickets3JsonResponse
  property_count: 1
  slug: comunix-get-api-v2-tickets3-json-response
- name: GetApiV2UserProfilesResponse
  property_count: 1
  slug: comunix-get-api-v2-user-profiles-response
- name: PostApiSunshineObjectsObjectidRequest
  property_count: 6
  slug: comunix-post-api-sunshine-objects-objectid-request
- name: PostApiSunshineSunshineidTypesRequest
  property_count: 10
  slug: comunix-post-api-sunshine-sunshineid-types-request
- name: PostApiV2UserProfilesEventsRequest
  property_count: 12
  slug: comunix-post-api-v2-user-profiles-events-request
- name: PutApiV2UserProfilesRequest
  property_count: 7
  slug: comunix-put-api-v2-user-profiles-request
- name: PutApiV2UserProfilesResponse
  property_count: 9
  slug: comunix-put-api-v2-user-profiles-response
jsonld:
- class_count: 19
  name: Comunix Context
  property_count: 53
  slug: comunix-context
layout: provider
modified: '2026-10-10'
name: Comunix
nav: Providers
network: true
overview: 'Comunix is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Comunix API, Incidents API, Register API, and 4 more. Tagged areas include Gaming, Social, Live, Video Chat, and Poker.


  The Comunix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Comunix''s developer surface includes authentication, engineering blog, getting-started guide, documentation, support, and 17 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Comunix API Rules
  rule_count: 12
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 2
  slug: comunix-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 31.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 28.1
    developer_ergonomics: 39.5
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 33.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/comunix/comunix-2026-11-03T125035.png
security:
- kind: authentication
  name: Comunix Authentication
  slug: comunix-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Comunix Domain Security
  slug: comunix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comunix
tags:
- Gaming
- Social
- Live
- Video Chat
- Poker
website: https://www.getcomunix.com
---
