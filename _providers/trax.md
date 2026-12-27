---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    consent_identity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Partner-facing REST API for the Trax retail intelligence platform: master data (stores, products, regions, retailers, targets, audit cycle sets), visit planning (routes, visit types, tasks, assortment'
  name: Trax Retail Platform API
  slug: trax-retail-platform-api
- baseURL: https://services.traxretail.com
  baseurl_source: declared
  description: 'Trax API as documented publicly: 48 operations. Contract generated from the documentation by API Evangelist (2026-10-20); not the provider''s own document.'
  name: Trax API
  slug: trax-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/trax/rate-limits/trax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trax-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trax/rules/trax-rules.yml
  title: ''
  type: Spectral
  url: rules/trax-rules.yml
- group: design
  href: https://artifacts.apis.io/trax/json-ld/trax-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trax-context.jsonld
- group: design
  href: https://artifacts.apis.io/trax/vocabulary/trax-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trax-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/trax/hosts/trax-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trax-hosts.yml
- group: other
  href: https://artifacts.apis.io/trax/vendors/trax-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trax-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://traxretail.com/media/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.apidoc.traxretail.com/sso-adfs-setup
- group: auth
  href: https://artifacts.apis.io/trax/security/trax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trax-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.apidoc.traxretail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.apidoc.traxretail.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.apidoc.traxretail.com/input-api
- group: company
  title: ''
  type: Website
  url: https://traxretail.com/
- group: company
  title: ''
  type: Blog
  url: https://traxretail.com/resources-content-types/blogs/
- group: operate
  title: ''
  type: Support
  url: https://traxretail.com/get-in-touch
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traxretail.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traxretail.com/terms-conditions/
- group: auth
  href: https://artifacts.apis.io/trax/authentication/trax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trax-authentication.yml
- group: design
  href: https://artifacts.apis.io/trax/conventions/trax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trax-conventions.yml
- group: design
  href: https://artifacts.apis.io/trax/lifecycle/trax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trax-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/trax/packages/trax-packages.yml
  title: ''
  type: Packages
  url: packages/trax-packages.yml
- group: build
  href: https://artifacts.apis.io/trax/packages/trax-packages.yml
  title: ''
  type: SDKs
  url: packages/trax-packages.yml
- group: design
  href: https://artifacts.apis.io/trax/conformance/trax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trax-conformance.yml
- group: design
  href: https://artifacts.apis.io/trax/data-model/trax-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trax-data-model.yml
- group: agent
  href: https://artifacts.apis.io/trax/llms/trax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trax-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trax/terms/trax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trax/privacy/trax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trax/eligibility/trax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trax-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/trax/data-license/trax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trax-data-license.yml
- group: company
  title: ''
  type: Blog
  url: https://traxretail.com/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://www.apidoc.traxretail.com/mcp
  - status: 200
    url: https://traxretail.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Trax (Trax Retail) is a cloud-based retail intelligence platform that uses computer vision and image recognition to turn shelf photographs into real-time, actionable in-store insights for consumer packaged goods (CPG) brands and retailers. Its platform measures on-shelf availability, planogram and pricing compliance, share of shelf, promotional execution, and competitor activity across retail locations. Trax exposes a partner API surface for master data management (stores, products, regions, retailers), visit planning (routes, tasks, assortments), in-store execution via the Scene Mobile SDK and Input API (sessions, scenes, images), and analysis output/notification services, plus SSO and a Salesforce connector. Trax merged with FORM to combine retail image recognition with task management and workflow automation, and is a portfolio company of the SoftBank Vision Fund.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trax.png
json_schemas:
- name: GetApiVersionnumberProjectnameEntityStoreResponse
  property_count: 22
  slug: trax-get-api-versionnumber-projectname-entity-store-response
- name: GetApiVersionnumberProjectnameMetadataFileStatusMetadataFile
  property_count: 13
  slug: trax-get-api-versionnumber-projectname-metadata-file-status-metadata-file
- name: GetTargetsApiVersionnumberProjectsProjectnameUploadsDetailsU
  property_count: 13
  slug: trax-get-targets-api-versionnumber-projects-projectname-uploads-details-u
- name: GetTargetsApiVersionnumberProjectsProjectnameUploadsResponse
  property_count: 14
  slug: trax-get-targets-api-versionnumber-projects-projectname-uploads-response
- name: PostTargetsApiVersionnumberProjectsProjectnameUploadsUpdateU2
  property_count: 13
  slug: trax-post-targets-api-versionnumber-projects-projectname-uploads-update-u2
- name: PutApiVersionnumberProjectnameSessionSessionuidScenesSceneui2
  property_count: 38
  slug: trax-put-api-versionnumber-projectname-session-sessionuid-scenes-sceneui2
jsonld:
- class_count: 45
  name: Trax Context
  property_count: 186
  slug: trax-context
layout: provider
modified: '2026-07-21'
name: Trax
nav: Providers
network: true
overview: 'Trax is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Retail, Computer Vision, and Image Recognition.


  The Trax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trax''s developer surface includes getting-started guide, documentation, API reference, engineering blog, support, authentication, and 24 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 1
  name: Trax Rate Limits
  slug: trax-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Trax API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: trax-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 40.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.78
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 30.1
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 40.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trax/trax-2026-09-02T164151.png
security:
- kind: authentication
  name: Trax Authentication
  slug: trax-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Trax Domain Security
  slug: trax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trax
tags:
- Company
- Enterprise
- Retail
- Computer Vision
- Image Recognition
- Consumer Packaged Goods
- Retail Execution
- Merchandising
- Software-as-a-Service
- Retail Management
- In-store Analytics
- Shelf Execution
- Pricing Compliance
- Field Team Productivity
website: https://traxretail.com/
---
