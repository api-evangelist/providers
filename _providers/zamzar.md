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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Zamzar Agentic Access
  operation_count: 17
  slug: zamzar-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.zamzar.com/v1/
  baseurl_source: declared
  description: View account and plan information
  name: Zamzar Account API
  slug: zamzar-account-api
- baseURL: https://api.zamzar.com/v1/
  baseurl_source: declared
  description: Create, retrieve or delete files
  name: Zamzar Files API
  slug: zamzar-files-api
- baseURL: https://api.zamzar.com/v1/
  baseurl_source: declared
  description: List supported source and target formats
  name: Zamzar Formats API
  slug: zamzar-formats-api
- baseURL: https://api.zamzar.com/v1/
  baseurl_source: declared
  description: Import files from an external URL, (S)FTP server or Amazon S3 bucket
  name: Zamzar Imports API
  slug: zamzar-imports-api
- baseURL: https://api.zamzar.com/v1/
  baseurl_source: declared
  description: Start a new conversion job plus related operations
  name: Zamzar Jobs API
  slug: zamzar-jobs-api
- baseURL: https://api.zamzar.com/v1/
  baseurl_source: declared
  description: Get started with the Zamzar API
  name: Zamzar Welcome API
  slug: zamzar-welcome-api
artifact_total: 31
collections:
- collection_type: open
  name: Zamzar Account API
  slug: open-zamzar-account-api
- collection_type: open
  name: Zamzar Account Files API
  slug: open-zamzar-files-api
- collection_type: open
  name: Zamzar Account Formats API
  slug: open-zamzar-formats-api
- collection_type: open
  name: Zamzar Account Imports API
  slug: open-zamzar-imports-api
- collection_type: open
  name: Zamzar Account Jobs API
  slug: open-zamzar-jobs-api
- collection_type: open
  name: Zamzar Account Welcome API
  slug: open-zamzar-welcome-api
common:
- group: agent
  href: https://artifacts.apis.io/zamzar/agentic-access/zamzar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zamzar-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zamzar/security/zamzar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zamzar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zamzar/authentication/zamzar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zamzar-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.zamzar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zamzar.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zamzar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zamzar
- group: company
  title: ''
  type: Blog
  url: https://blog.zamzar.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.zamzar.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.zamzarstatus.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/zamzar
- group: commercial
  href: https://artifacts.apis.io/zamzar/plans/zamzar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zamzar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zamzar/rate-limits/zamzar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zamzar-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zamzar/finops/zamzar-finops.yml
  title: ''
  type: FinOps
  url: finops/zamzar-finops.yml
created: '2026-06-13'
description: Zamzar is an online file conversion platform with a REST API for converting files between 100+ formats including documents, videos, audio, images, and CAD files. The API supports over 1,100 distinct format conversions processed asynchronously using a credit-based billing model. File sources include direct upload, HTTP/FTP/SFTP URLs, and Amazon S3. Both a production environment and a sandbox environment are provided for development.
examples:
- key_count: 4
  name: Get Account
  slug: get-account
- key_count: 4
  name: List Formats
  slug: list-formats
- key_count: 4
  name: Start Import
  slug: start-import
- key_count: 4
  name: Submit Job
  slug: submit-job
- key_count: 4
  name: Upload File
  slug: upload-file
finops:
- has_sources: false
  method: generated
  name: Zamzar Finops
  primary_unit: ''
  service_category: ''
  slug: zamzar-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zamzar.png
json_schemas:
- name: Account
  property_count: 3
  slug: account
- name: Failure
  property_count: 2
  slug: failure
- name: File
  property_count: 6
  slug: file
- name: Format
  property_count: 2
  slug: format
- name: Import
  property_count: 8
  slug: import
- name: Job
  property_count: 13
  slug: job
jsonld:
- class_count: 36
  name: Zamzar Context
  property_count: 3
  slug: zamzar-context
layout: provider
modified: '2026-06-13'
name: Zamzar
nav: Providers
network: true
overview: 'Zamzar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Files API, Formats API, and 3 more. Tagged areas include File Conversion, Documents, Video, Audio, and Image.


  The Zamzar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zamzar''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Zamzar Plans Pricing
  plan_count: 5
  slug: zamzar-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Zamzar Rate Limits
  slug: zamzar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zamzar — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zamzar-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.0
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
    base: 33.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 61.6
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 32.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/zamzar/zamzar-2026-06-20T201800.png
security:
- kind: authentication
  name: Zamzar Authentication
  slug: zamzar-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zamzar Domain Security
  slug: zamzar-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: zamzar
tags:
- File Conversion
- Documents
- Video
- Audio
- Image
- CAD
- REST API
website: https://www.zamzar.com/
---
