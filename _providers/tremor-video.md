---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://services.amobee.com/campaign/v5/api
  baseurl_source: declared
  description: REST API for the Nexxen DSP (formerly Amobee / Tremor Video DSP) Campaign Management service — advertisers, insertion orders, packages, line items, ads, creatives, audience segments, retargeting segme
  name: Nexxen DSP API
  slug: nexxen-dsp-api
- baseURL: https://services.amobee.com/accounts/v1/api
  baseurl_source: declared
  description: OAuth2 client-credentials token service for the Nexxen DSP APIs. A client POSTs its client_id and client_secret with grant_type=client_credentials as a JSON body and receives an access_token used as a
  name: Nexxen DSP Token Service
  slug: nexxen-dsp-token-service
- baseURL: https://services.amobee.com/reporting/v2/api
  baseurl_source: declared
  description: 'Asynchronous reporting service for the Nexxen DSP. A report is submitted as a query (aggregationType, startTime/endTime, filters by objectType, optional S3 outputPath), answered with 202 Accepted and '
  name: Nexxen DSP Reporting API
  slug: nexxen-dsp-reporting-api
- baseURL: https://services.amobee.com/device/v1/api
  baseurl_source: declared
  description: 'Read-only reference service for the device taxonomy used in Nexxen DSP line-item targeting — device types, operating systems, manufacturers and individual devices, each listable and retrievable by id '
  name: Nexxen DSP Device API
  slug: nexxen-dsp-device-api
- baseURL: https://services.amobee.com/location/v1/api
  baseurl_source: declared
  description: Read-only geographic reference service for Nexxen DSP geo targeting — continents, countries, regions, cities, DMAs, named places and street addresses, each listable and retrievable by id, with regions
  name: Nexxen DSP Location API
  slug: nexxen-dsp-location-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/tremor-video/security/tremor-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tremor-video-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexxen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.postman.com/nexxen-api/nexxen/documentation/9md8q3a/nexxen-dsp-apis
- group: docs
  title: ''
  type: APIReference
  url: https://www.postman.com/nexxen-api/nexxen/collection/9md8q3a/nexxen-dsp-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://www.postman.com/nexxen-api/nexxen/collection/9md8q3a/nexxen-dsp-apis
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/nexxen-api/nexxen/
- group: start
  title: ''
  type: Login
  url: https://login.amobee.com/portal/amobee/dsp/login
- group: auth
  href: https://artifacts.apis.io/tremor-video/authentication/tremor-video-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tremor-video-authentication.yml
- group: design
  href: https://artifacts.apis.io/tremor-video/conventions/tremor-video-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tremor-video-conventions.yml
- group: design
  href: https://artifacts.apis.io/tremor-video/data-model/tremor-video-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tremor-video-data-model.yml
- group: design
  href: https://artifacts.apis.io/tremor-video/conformance/tremor-video-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tremor-video-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tremor-video/mcp/tremor-video-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tremor-video-mcp.yml
- group: build
  href: https://artifacts.apis.io/tremor-video/packages/tremor-video-packages.yml
  title: ''
  type: Packages
  url: packages/tremor-video-packages.yml
- group: agent
  href: https://artifacts.apis.io/tremor-video/llms/tremor-video-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tremor-video-llms.txt
- group: design
  href: https://artifacts.apis.io/tremor-video/lifecycle/tremor-video-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tremor-video-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/tremor-video/collections/tremor-video.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/tremor-video.postman_collection.json
- group: build
  href: https://artifacts.apis.io/tremor-video/examples/tremor-video-examples.yml
  title: ''
  type: Examples
  url: examples/tremor-video-examples.yml
- group: design
  href: https://artifacts.apis.io/tremor-video/errors/tremor-video-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tremor-video-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/tremor-video/rate-limits/tremor-video-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tremor-video-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tremor-video/plans/tremor-video-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tremor-video-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tremor-video/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tremor-video/llms/tremor-video-nexxen-llms.txt
  title: Provider-published llms.txt (verbatim)
  type: LLMsTxt
  url: llms/tremor-video-nexxen-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexxen.com/master-service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexxen.com/services-privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://nexxen.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://nexxen.com/contact-us/
- group: agent
  href: https://artifacts.apis.io/tremor-video/well-known/tremor-video-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tremor-video-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tremor-video/scopes/tremor-video-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tremor-video-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/tremor-video/terms/tremor-video-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tremor-video-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tremor-video/eligibility/tremor-video-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tremor-video-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tremor-video/data-license/tremor-video-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tremor-video-data-license.yml
created: '2026-07-17'
description: Tremor Video DSP is the demand-side platform originally built by Tremor Video and Tremor International; following the consolidation of Tremor Video DSP and Amobee it is now marketed as the Nexxen DSP, part of the unified Nexxen advertising stack (DSP, SSP, Ad Server and Data Platform). It offers a REST API for programmatic and connected-TV (CTV) advertising operations, letting partners manage advertisers, insertion orders, packages, line items, ads, creatives, audience segments, inventory and publisher deals, plus read-only device and geographic reference services and an asynchronous reporting service. The four services sit behind one gateway at services.amobee.com and share a single OAuth2 client-credentials bearer token. Nexxen publishes no OpenAPI; the machine-readable contract is a public Postman collection of 94 requests with 75 saved response examples, and API credentials are provisioned inside an existing DSP contract.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tremor-video.png
layout: provider
modified: '2026-08-13'
name: Tremor Video
nav: Providers
network: true
overview: 'Tremor Video is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Nexxen DSP API, Nexxen DSP Token Service, Nexxen DSP Reporting API, and 2 more. Tagged areas include Company, MarTech, Advertising, AdTech, and DSP.


  Tremor Video''s developer surface includes documentation, API reference, getting-started guide, authentication, code examples, engineering blog, support, and 24 more developer resources.'
plans:
- name: Tremor Video Plans Pricing
  plan_count: 0
  slug: tremor-video-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Tremor Video Rate Limits
  slug: tremor-video-rate-limits
scopes:
- name: Tremor Video Scopes
  scope_count: 1
  slug: tremor-video-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 28.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.56
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 28.6
  previous_composite: 30.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tremor-video/tremor-video-2026-09-02T164210.png
security:
- kind: authentication
  name: Tremor Video Authentication
  slug: tremor-video-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tremor Video Domain Security
  slug: tremor-video-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Authenticate against the Nexxen DSP API and read a resource list
  slug: tremor-video-authenticate-and-read
  url: https://artifacts.apis.io/tremor-video/skills/tremor-video-authenticate-and-read.md
- name: Build a Nexxen DSP campaign end to end
  slug: tremor-video-build-a-campaign
  url: https://artifacts.apis.io/tremor-video/skills/tremor-video-build-a-campaign.md
- name: Run a Nexxen DSP performance report
  slug: tremor-video-run-a-report
  url: https://artifacts.apis.io/tremor-video/skills/tremor-video-run-a-report.md
slug: tremor-video
tags:
- Company
- MarTech
- Advertising
- AdTech
- DSP
- Programmatic
- CTV
- Video Advertising
website: https://nexxen.com/
---
