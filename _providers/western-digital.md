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
    error_semantics: false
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Western Digital Agentic Access
  operation_count: 16
  slug: western-digital-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 1
apis:
- baseURL: https://device.mycloud.com
  baseurl_source: declared
  description: OAuth 2.0 authorization and token operations.
  name: western-digital Authentication API
  slug: western-digital-authentication-api
- baseURL: https://device.mycloud.com
  baseurl_source: declared
  description: Retrieve dynamic service endpoint configuration.
  name: western-digital Configuration API
  slug: western-digital-configuration-api
- baseURL: https://device.mycloud.com
  baseurl_source: declared
  description: Device registration and discovery.
  name: western-digital Device API
  slug: western-digital-device-api
- baseURL: https://device.mycloud.com
  baseurl_source: declared
  description: File and folder CRUD operations.
  name: western-digital Files API
  slug: western-digital-files-api
- baseURL: https://device.mycloud.com
  baseurl_source: declared
  description: Search files by parent directory.
  name: western-digital Search API
  slug: western-digital-search-api
- baseURL: https://device.mycloud.com
  baseurl_source: declared
  description: Create and manage file shares.
  name: western-digital Sharing API
  slug: western-digital-sharing-api
- baseURL: https://device.mycloud.com
  baseurl_source: declared
  description: User account information.
  name: western-digital User API
  slug: western-digital-user-api
artifact_total: 29
collections:
- collection_type: open
  name: WD My Cloud Home Authentication API
  slug: open-western-digital-authentication-api
- collection_type: open
  name: WD My Cloud Home Authentication Configuration API
  slug: open-western-digital-configuration-api
- collection_type: open
  name: WD My Cloud Home Authentication Device API
  slug: open-western-digital-device-api
- collection_type: open
  name: WD My Cloud Home Authentication Files API
  slug: open-western-digital-files-api
- collection_type: open
  name: WD My Cloud Home API
  slug: open-western-digital-my-cloud-home
- collection_type: open
  name: WD My Cloud Home Authentication Search API
  slug: open-western-digital-search-api
- collection_type: open
  name: WD My Cloud Home Authentication Sharing API
  slug: open-western-digital-sharing-api
- collection_type: open
  name: WD My Cloud Home Authentication User API
  slug: open-western-digital-user-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/western-digital/overview
- group: commercial
  href: https://artifacts.apis.io/western-digital/plans/western-digital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/western-digital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/western-digital/rate-limits/western-digital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/western-digital-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/western-digital/finops/western-digital-finops.yml
  title: ''
  type: FinOps
  url: finops/western-digital-finops.yml
- group: agent
  href: https://artifacts.apis.io/western-digital/agentic-access/western-digital-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/western-digital-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/western-digital/security/western-digital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/western-digital-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/western-digital/authentication/western-digital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/western-digital-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.westerndigital.com
- group: start
  title: ''
  type: Portal
  url: https://developer.westerndigital.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.westerndigital.com/develop/wd-my-cloud-home/
- group: build
  title: ''
  type: SDKs
  url: https://developer.westerndigital.com/develop/wd/sdk.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westerndigital.com/legal/privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westerndigital.com/legal/terms-of-use
- group: build
  title: ''
  type: GitHub
  url: https://github.com/westerndigitalcorporation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/western-digital
- group: build
  title: ''
  type: Integrations
  url: https://www.westerndigital.com/company/partners
- group: company
  title: ''
  type: Blog
  url: https://blog.westerndigital.com/feed/
- group: commercial
  href: https://artifacts.apis.io/western-digital/terms/western-digital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/western-digital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/western-digital/privacy/western-digital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/western-digital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/western-digital/eligibility/western-digital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/western-digital-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/western-digital/data-license/western-digital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/western-digital-data-license.yml
description: Western Digital is a global leader in data infrastructure, providing storage solutions including hard disk drives, solid state drives, flash memory, and data center systems. Their developer program exposes the WD My Cloud Home REST API enabling third-party applications to manage files, folders, thumbnails, shares, and user accounts stored on WD My Cloud Home devices.
examples:
- key_count: 2
  name: Western Digital Create Share Example
  slug: western-digital-create-share-example
- key_count: 2
  name: Western Digital List Files Example
  slug: western-digital-list-files-example
finops:
- has_sources: false
  method: generated
  name: Western Digital Finops
  primary_unit: request
  service_category: API
  slug: western-digital-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/western-digital.png
json_schemas:
- name: Device
  property_count: 9
  slug: western-digital-device
- name: File Item
  property_count: 9
  slug: western-digital-file
json_structures:
- name: Western Digital File Structure
  property_count: 0
  slug: western-digital-file-structure
jsonld:
- class_count: 0
  name: Western Digital Context
  property_count: 20
  slug: western-digital-context
layout: provider
modified: '2026-05-19'
name: Western Digital
nav: Providers
network: true
overview: 'Western Digital publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including western-digital Authentication API, western-digital Configuration API, western-digital Device API, and 4 more. Tagged areas include Fortune 500.


  The Western Digital catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Western Digital''s developer surface includes authentication, developer portal, documentation, GitHub presence, engineering blog, and 16 more developer resources.'
plans:
- name: Western Digital Plans Pricing
  plan_count: 3
  slug: western-digital-plans-pricing
press:
- date: ''
  title: We Drive Certainty in the AI Era | Brand Evolution
  url: https://www.westerndigital.com/company/campaign/we-drive
- date: ''
  title: Western Digital Accelerates Storage Innovation for AI Era
  url: https://www.westerndigital.com/company/newsroom/press-releases/2026/2026-02-03-western-digital-accelerates-storage-innovation-for-ai-era
- date: ''
  title: Western Digital Doubles Down On AI Data Centers And ...
  url: https://finance.yahoo.com/news/western-digital-doubles-down-ai-070806616.html
- date: ''
  title: Western Digital Unveiled Go-Forward Strategy at Investor ...
  url: https://investor.wdc.com/news-releases/news-release-details/western-digital-unveiled-go-forward-strategy-investor-day-2025
- date: ''
  title: Western Digital forecasts quarterly revenue above ...
  url: https://www.reuters.com/business/western-digital-forecasts-quarterly-revenue-above-estimates-ai-storage-demand-2026-04-30/
random_paper: 35
rate_limits:
- limit_count: 5
  name: Western Digital Rate Limits
  slug: western-digital-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Western Digital — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: western-digital-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Western Digital API Rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: western-digital-rules
score:
  band: developing
  composite: 42.5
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
    base: 42.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.5
  coverage:
    artifact_dirs: 29
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 66.6
    developer_ergonomics: 47.7
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/western-digital/western-digital-2026-06-20T201446.png
security:
- kind: authentication
  name: Western Digital Authentication
  slug: western-digital-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Western Digital Domain Security
  slug: western-digital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: western-digital
tags:
- Fortune 500
website: https://www.westerndigital.com
---
