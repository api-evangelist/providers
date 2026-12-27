---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Synspective Agentic Access
  operation_count: 16
  slug: synspective-agentic-access
  summary_line: 16 operations · 6 acting
api_count: 3
apis:
- baseURL: https://{dataPlatformHostname}/v2
  baseurl_source: declared
  description: The archive-order API from Synspective, for archive-order.
  name: Synspective Archive Order API
  slug: synspective-archive-order-api
- baseURL: https://{dataPlatformHostname}/v2
  baseurl_source: declared
  description: The catalog API from Synspective, for catalog.
  name: Synspective Catalog API
  slug: synspective-catalog-api
- baseURL: https://{dataPlatformHostname}/v2
  baseurl_source: declared
  description: The order API from Synspective, for order.
  name: Synspective Order API
  slug: synspective-order-api
- baseURL: https://{dataPlatformHostname}/v2
  baseurl_source: declared
  description: The product-data API from Synspective, for product-data.
  name: Synspective Product Data API
  slug: synspective-product-data-api
- baseURL: https://{dataPlatformHostname}/v2
  baseurl_source: declared
  description: The tasking API from Synspective, for tasking.
  name: Synspective Tasking API
  slug: synspective-tasking-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/synspective/agentic-access/synspective-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synspective-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/synspective/rules/synspective-rules.yml
  title: ''
  type: Spectral
  url: rules/synspective-rules.yml
- group: design
  href: https://artifacts.apis.io/synspective/json-ld/synspective-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/synspective-context.jsonld
- group: design
  href: https://artifacts.apis.io/synspective/vocabulary/synspective-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synspective-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/synspective/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/synspective/data-model/synspective-data-model.yml
  title: ''
  type: DataModel
  url: data-model/synspective-data-model.yml
- group: operate
  href: https://artifacts.apis.io/synspective/changelog/synspective-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/synspective-changelog.yml
- group: design
  href: https://artifacts.apis.io/synspective/conventions/synspective-conventions.yml
  title: ''
  type: Conventions
  url: conventions/synspective-conventions.yml
- group: operate
  href: https://artifacts.apis.io/synspective/lifecycle/synspective-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/synspective-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/synspective/lifecycle/synspective-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/synspective-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/synspective/errors/synspective-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/synspective-error-codes.yml
- group: design
  href: https://artifacts.apis.io/synspective/errors/synspective-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/synspective-problem-types.yml
- group: design
  href: https://artifacts.apis.io/synspective/conformance/synspective-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synspective-conformance.yml
- group: other
  href: https://artifacts.apis.io/synspective/overlays/synspective-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/synspective-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/synspective/hosts/synspective-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/synspective-hosts.yml
- group: other
  href: https://artifacts.apis.io/synspective/vendors/synspective-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/synspective-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synspective
- group: auth
  href: https://artifacts.apis.io/synspective/authentication/synspective-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synspective-authentication.yml
- group: auth
  href: https://artifacts.apis.io/synspective/security/synspective-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synspective-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.synspective.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.synspective.com/document/
- group: operate
  title: ''
  type: Support
  url: https://www.synspective.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.synspective.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synspective.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synspective.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.synspective.com/security-policy/
- group: company
  title: ''
  type: About
  url: https://www.synspective.com/company/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.synspective.com/ir/
- group: company
  title: ''
  type: Careers
  url: https://careers.synspective.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synspective/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/synspective
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCDaki6y8oEoQkKS1dec3rLA
created: '2026-12-22'
description: Synspective Inc. is a Tokyo-based Earth observation company that builds and operates StriX, a constellation of small 100kg-class synthetic aperture radar (SAR) satellites that image the Earth day or night in any weather. It sells StriX and ALOS-4 SAR data and cloud-based analytics solutions (land displacement monitoring, flood and disaster damage assessment, offshore wind and wave, forest inventory, object detection) to government and commercial customers, and offers a Synspective Data Platform with archive search, tasking and download services, including an API service for SAR data archive search, new acquisition tasking and data download.
image: https://www.synspective.com/files/co/meta/ogp.png
json_schemas:
- name: ArchiveOrderDto
  property_count: 11
  slug: synspective-archive-order-dto
- name: ArchiveOrderSearchDto
  property_count: 4
  slug: synspective-archive-order-search-dto
- name: ProductDataStacSearchDto
  property_count: 9
  slug: synspective-product-data-stac-search-dto
- name: StacFullSearchDto
  property_count: 9
  slug: synspective-stac-full-search-dto
- name: TaskingCreateDto
  property_count: 7
  slug: synspective-tasking-create-dto
- name: TaskingDto
  property_count: 26
  slug: synspective-tasking-dto
jsonld:
- class_count: 81
  name: Synspective Context
  property_count: 159
  slug: synspective-context
layout: provider
modified: '2026-12-24'
name: Synspective
nav: Providers
network: true
overview: 'Synspective publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Archive Order API, Catalog API, Order API, and 2 more. Tagged areas include Company, Satellite, Earth Observation, SAR, and Geospatial.


  The Synspective catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Synspective''s developer surface includes changelog, authentication, documentation, support, engineering blog, YouTube channel, and 26 more developer resources.'
plans:
- name: Synspective Plans Pricing
  plan_count: 0
  slug: synspective-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Synspective Rate Limits
  slug: synspective-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Synspective API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 3
  slug: synspective-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.25
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 63.4
    developer_ergonomics: 29.7
    discoverability: 71.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Synspective Authentication
  slug: synspective-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Synspective Domain Security
  slug: synspective-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: search-and-order-archive-sar-data
  slug: synspective-search-and-order-archive-sar-data
  url: https://artifacts.apis.io/synspective/skills/synspective-search-and-order-archive-sar-data.md
- name: task-a-new-sar-acquisition
  slug: synspective-task-a-new-sar-acquisition
  url: https://artifacts.apis.io/synspective/skills/synspective-task-a-new-sar-acquisition.md
- name: synspective-tasking-register-and-monitor
  slug: synspective-tasking-register-and-monitor
  url: https://artifacts.apis.io/synspective/skills/synspective-tasking-register-and-monitor.md
slug: synspective
tags:
- Company
- Satellite
- Earth Observation
- SAR
- Geospatial
- Remote Sensing
- Space
- Disaster Response
website: https://www.synspective.com/
---
