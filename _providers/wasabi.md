---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The Wasabi S3 API is a 100% bit-compatible implementation of the Amazon S3 REST API for creating and managing buckets, uploading and retrieving objects, controlling access, and managing lifecycle poli
  name: Wasabi S3 API
  slug: wasabi-s3-api
- description: The Wasabi Account Control Management API provides programmatic access to account management, user and sub-account provisioning, IAM policy management, access key management, and account utilization d
  name: Wasabi Account Control Management (WACM) API
  slug: wasabi-account-control-api
- description: The Wasabi Stats API provides access to utilization analytics and storage statistics for accounts, including storage usage, bandwidth metrics, and cost utilization data for reporting and FinOps purpos
  name: Wasabi Stats API
  slug: wasabi-stats-api
- description: The Wasabi AiR (AI Ready) API provides AI-powered media intelligence capabilities for objects stored in Wasabi, enabling content analysis, tagging, and search across media assets stored in Wasabi buck
  name: Wasabi AiR API
  slug: wasabi-air-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/wasabi/security/wasabi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wasabi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wasabi/security/wasabi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wasabi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wasabi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wasabi.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/wasabi-tech
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wasabitechnologies/
- group: company
  title: ''
  type: Blog
  url: https://wasabi.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://wasabi.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wasabi.com
- group: other
  title: ''
  type: X
  url: https://x.com/wasabi_cloud
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/wasabi-dev
- group: commercial
  href: https://artifacts.apis.io/wasabi/plans/wasabi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wasabi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wasabi/rate-limits/wasabi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wasabi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wasabi/finops/wasabi-finops.yml
  title: ''
  type: FinOps
  url: finops/wasabi-finops.yml
- group: other
  href: https://artifacts.apis.io/wasabi/compliance/wasabi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wasabi-compliance.yml
created: 2026-06-13
description: Wasabi Hot Cloud Storage is an S3-compatible object storage service offering a REST API that mirrors the Amazon S3 API for storing, retrieving, and managing objects and buckets. Wasabi provides always-consistent storage at lower cost than hyperscale providers, with no egress fees, no API request fees, and enterprise-grade performance across multiple global regions.
finops:
- has_sources: false
  method: generated
  name: Wasabi Finops
  primary_unit: ''
  service_category: ''
  slug: wasabi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wasabi.png
jsonld:
- class_count: 0
  name: Wasabi Context
  property_count: 0
  slug: wasabi-context
layout: provider
modified: '2026-06-13'
name: Wasabi
nav: Providers
network: true
overview: 'Wasabi is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Storage, Object Storage, S3 Compatible, REST API, and Hot Storage.


  The Wasabi catalog on APIs.io includes 1 JSON-LD context.


  Wasabi''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Wasabi Plans Pricing
  plan_count: 2
  slug: wasabi-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Wasabi Rate Limits
  slug: wasabi-rate-limits
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 23.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 7.9
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 26.2
  previous_composite: 24.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wasabi/wasabi-2026-06-20T201235.png
security:
- kind: domain-security
  name: Wasabi Domain Security
  slug: wasabi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Wasabi Trust Center
  slug: wasabi-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: wasabi
tags:
- Cloud Storage
- Object Storage
- S3 Compatible
- REST API
- Hot Storage
- Buckets
- Objects
- Media Storage
- Backup
- Enterprise Storage
- Storage
website: https://wasabi.com
---
