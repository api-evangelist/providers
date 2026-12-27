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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Bright MLS Agentic Access
  operation_count: 7
  slug: bright-mls-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 3
apis:
- description: 'OData-based RESO Web API giving licensed vendors access to Bright MLS listing data described by the RESO Data Dictionary; the $metadata document and the service root require a bearer token (anonymous '
  name: Bright MLS RESO Web API
  slug: bright-mls-reso-web-api
- description: ShowingHub is an MLS-provided service for interoperability between showing-scheduling systems, covering registrations and transfers, appointments and event notifications through subscriptions; per-env
  name: Bright MLS ShowingHub API
  slug: bright-mls-showinghub-api
- baseURL: https://bright-reso.brightmls.com/RESO/OData/bright
  baseurl_source: declared
  description: The Auth API from Bright MLS — 1 operation(s) for auth.
  name: Bright MLS Auth API
  phrasing_intents:
  - id: postDatahubAuthToken
    intent: Get a DataHub access token
    question: How do I get an access token for the DataHub distribution service?
  phrasing_ops: 1
  slug: bright-mls-auth-api
- baseURL: https://bright-reso.brightmls.com/RESO/OData/bright
  baseurl_source: declared
  description: The Listing API from Bright MLS — 2 operation(s) for listing.
  name: Bright MLS Listing API
  phrasing_intents:
  - id: getDatahubListingDeltaByDate
    intent: Get the daily listing delta package
    question: Where do I download the new listing data received each day?
  - id: getDatahubListingHistoricalByDate
    intent: Get the full listing history up to a date
    question: Can I get all listing data from the start up to a specific date?
  phrasing_ops: 2
  slug: bright-mls-listing-api
- baseURL: https://bright-reso.brightmls.com/RESO/OData/bright
  baseurl_source: declared
  description: Operations available to Manifests
  name: Bright MLS Manifests API
  phrasing_intents:
  - id: getManifestsByUuid
    intent: Get a media vendor manifest
    question: How do I retrieve a media manifest I uploaded earlier?
  - id: postManifests
    intent: Upload a media vendor manifest
    question: How do I upload a manifest of media files for a property?
  phrasing_ops: 2
  slug: bright-mls-manifests-api
- baseURL: https://bright-reso.brightmls.com/RESO/OData/bright
  baseurl_source: declared
  description: The User API from Bright MLS — 1 operation(s) for user.
  name: Bright MLS User API
  phrasing_intents:
  - id: postDatahubUser
    intent: Onboard a user into the Datahub system
    question: How do I provision a new user into the Datahub API?
  phrasing_ops: 1
  slug: bright-mls-user-api
- baseURL: https://bright-reso.brightmls.com/RESO/OData/bright
  baseurl_source: declared
  description: The Data Hub API from Bright MLS — 1 operation(s) for data hub.
  name: Bright MLS Data Hub API
  phrasing_intents:
  - id: postDatahub
    intent: Ingest data into the data lake
    question: How do I push listing, member or office data into the data lake?
  phrasing_ops: 1
  slug: bright-mls-data-hub-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/bright-mls/capabilities/bright-mls-capability-edges.yml
  title: Bright MLS Business Capability Map
  type: CapabilityMap
  url: capabilities/bright-mls-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/bright-mls/plans/bright-mls-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bright-mls-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bright-mls/agentic-access/bright-mls-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bright-mls-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bright-mls/rules/bright-mls-rules.yml
  title: ''
  type: Spectral
  url: rules/bright-mls-rules.yml
- group: design
  href: https://artifacts.apis.io/bright-mls/json-ld/bright-mls-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bright-mls-context.jsonld
- group: design
  href: https://artifacts.apis.io/bright-mls/vocabulary/bright-mls-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bright-mls-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bright-mls/data-model/bright-mls-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bright-mls-data-model.yml
- group: design
  href: https://artifacts.apis.io/bright-mls/errors/bright-mls-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bright-mls-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bright-mls/conformance/bright-mls-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bright-mls-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bright-mls/llms/bright-mls-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bright-mls-llms.txt
- group: other
  href: https://artifacts.apis.io/bright-mls/hosts/bright-mls-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bright-mls-hosts.yml
- group: other
  href: https://artifacts.apis.io/bright-mls/vendors/bright-mls-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bright-mls-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bright-mls/authentication/bright-mls-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bright-mls-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bright-mls/security/bright-mls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bright-mls-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightmls.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.brightmls.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.brightmls.com/benefits/developers
- group: operate
  title: ''
  type: Support
  url: https://support.brightmls.com/s/
- group: start
  title: ''
  type: Login
  url: https://login.brightmls.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brightmls.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightmls.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightmls.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.brightmls.com/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BrightMLS
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brightmls.com/
- group: commercial
  href: https://artifacts.apis.io/bright-mls/terms/bright-mls-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bright-mls-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bright-mls/privacy/bright-mls-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bright-mls-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bright-mls/eligibility/bright-mls-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bright-mls-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bright-mls/ai-preferences/bright-mls-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bright-mls-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bright-mls/data-license/bright-mls-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bright-mls-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.brightmls.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Bright MLS is one of the largest multiple listing services in the United States, serving real estate professionals across the Mid-Atlantic. Its developer portal (developer.brightmls.com, a SwaggerHub Portal) documents the RESO Web API (OData, RESO Data Dictionary 1.6 Platinum certified) for licensed listing data and the ShowingHub showing-scheduling interoperability API, and its public SwaggerHub registry publishes OpenAPI contracts for the Data Hub ingestion and DataLake distribution services and the Manifest Services API for media vendors.
finops:
- has_sources: true
  method: derived
  name: Bright MLS Finops
  primary_unit: quarter per subscriber
  service_category: ''
  slug: bright-mls-finops
  template: false
image: https://images.ctfassets.net/1g8q1frp41ix/19Q1y6e6KSRESmQY8117MC/28b12fb1278bf35568ad05efd3c7b577/social-share-default-image.jpg
json_schemas:
- name: authTokenBody
  property_count: 2
  slug: bright-mls-auth-token-body
- name: authTokenResponse
  property_count: 4
  slug: bright-mls-auth-token-response
- name: GetPackageResponse
  property_count: 4
  slug: bright-mls-get-package-response
- name: IngestionApiBody
  property_count: 3
  slug: bright-mls-ingestion-api-body
- name: Manifest
  property_count: 6
  slug: bright-mls-manifest
- name: userApiBody
  property_count: 4
  slug: bright-mls-user-api-body
- name: userApiResponse
  property_count: 4
  slug: bright-mls-user-api-response
- name: UuidResponse
  property_count: 1
  slug: bright-mls-uuid-response
jsonld:
- class_count: 19
  name: Bright Mls Context
  property_count: 35
  slug: bright-mls-context
layout: provider
modified: '2026-10-14'
name: Bright MLS
nav: Providers
network: true
overview: 'Bright MLS publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Listing API, Manifests API, and 4 more. Tagged areas include Company, Real Estate, MLS, RESO, and OData.


  The Bright MLS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bright MLS''s developer surface includes authentication, documentation, support, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Bright MLS Plans Pricing
  plan_count: 4
  slug: bright-mls-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Bright MLS API Rules
  rule_count: 12
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 1
  slug: bright-mls-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.03
  coverage:
    artifact_dirs: 33
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 66.1
    developer_ergonomics: 32.6
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 20.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bright-mls/bright-mls-2026-11-03T122612.png
security:
- kind: authentication
  name: Bright MLS Authentication
  slug: bright-mls-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Bright MLS Domain Security
  slug: bright-mls-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bright-mls
tags:
- Company
- Real Estate
- MLS
- RESO
- OData
- Listings
- Property Data
website: https://www.brightmls.com
---
