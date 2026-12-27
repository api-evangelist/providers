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
    markdown_negotiation: true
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Sitefinity CMS Agentic Access
  operation_count: 10
  slug: sitefinity-cms-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 1
apis:
- description: The Sitefinity CMS Pages API provides REST endpoints for managing the page hierarchy, page properties, page templates, and page nodes. Developers use it to automate page creation, update navigation st
  name: Sitefinity CMS Pages API
  slug: pages-api
- description: The Sitefinity CMS Users and Roles API provides REST endpoints for managing user accounts, roles, and permissions. Developers use this API to automate user provisioning, manage role assignments, and i
  name: Sitefinity CMS Users and Roles API
  slug: users-roles-api
- description: The Sitefinity CMS Media API provides REST endpoints for managing images, videos, documents, and other media items stored in Sitefinity libraries. Developers use it to upload, retrieve, update, and de
  name: Sitefinity CMS Media API
  slug: media-api
- description: The Sitefinity CMS Taxonomies API provides REST endpoints for managing taxonomies, categories, and tags used to classify and organize content. Developers use it to create classification structures, as
  name: Sitefinity CMS Taxonomies API
  slug: taxonomies-api
- baseURL: https://your-site.sitefinity.com/api/default
  baseurl_source: declared
  description: CRUD operations for blog post content items
  name: Sitefinity CMS Blog Posts API
  slug: sitefinity-cms-blog-posts-api
- baseURL: https://your-site.sitefinity.com/api/default
  baseurl_source: declared
  description: CRUD operations for event content items
  name: Sitefinity CMS Events API
  slug: sitefinity-cms-events-api
- baseURL: https://your-site.sitefinity.com/api/default
  baseurl_source: declared
  description: CRUD operations for news content items
  name: Sitefinity CMS News Items API
  slug: sitefinity-cms-news-items-api
artifact_total: 30
collections:
- collection_type: open
  name: Sitefinity CMS Content Blog Posts API
  slug: open-sitefinity-cms-blog-posts-api
- collection_type: open
  name: Sitefinity CMS Content API
  slug: open-sitefinity-cms-content-api
- collection_type: open
  name: Sitefinity CMS Content Blog Posts Events API
  slug: open-sitefinity-cms-events-api
- collection_type: open
  name: Sitefinity CMS Content Blog Posts News Items API
  slug: open-sitefinity-cms-news-items-api
common:
- group: commercial
  href: https://artifacts.apis.io/sitefinity-cms/plans/sitefinity-cms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitefinity-cms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sitefinity-cms/rate-limits/sitefinity-cms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sitefinity-cms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sitefinity-cms/finops/sitefinity-cms-finops.yml
  title: ''
  type: FinOps
  url: finops/sitefinity-cms-finops.yml
- group: agent
  href: https://artifacts.apis.io/sitefinity-cms/agentic-access/sitefinity-cms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sitefinity-cms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sitefinity-cms/security/sitefinity-cms-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sitefinity-cms-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sitefinity-cms/security/sitefinity-cms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sitefinity-cms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sitefinity-cms/security/sitefinity-cms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitefinity-cms-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sitefinity-cms/authentication/sitefinity-cms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sitefinity-cms-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sitefinity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/progress-sitefinity-cms
- group: company
  title: ''
  type: Website
  url: https://www.progress.com/sitefinity-cms
- group: docs
  title: ''
  type: Documentation
  url: https://www.progress.com/documentation/sitefinity-cms
- group: start
  title: ''
  type: Portal
  url: https://www.progress.com/documentation/sitefinity-cms/for-developers-rest-api
- group: company
  title: ''
  type: Blog
  url: https://www.progress.com/blogs/sitefinity
- group: operate
  title: ''
  type: Support
  url: https://www.progress.com/support
- group: design
  href: https://artifacts.apis.io/sitefinity-cms/json-ld/sitefinity-cms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sitefinity-cms-context.jsonld
- group: design
  href: https://artifacts.apis.io/sitefinity-cms/rules/sitefinity-cms-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sitefinity-cms-rules.yml
- group: design
  href: https://artifacts.apis.io/sitefinity-cms/vocabulary/sitefinity-cms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sitefinity-cms-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.progress.com/partners
- group: other
  href: https://artifacts.apis.io/sitefinity-cms/compliance/sitefinity-cms-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sitefinity-cms-compliance.yml
created: '2025-01-08'
description: Sitefinity CMS is a .NET-based content management system developed by Progress Software that provides REST APIs for managing content items, pages, users, roles, taxonomies, media, and e-commerce resources. Developers use the Sitefinity REST API to build headless front-ends, integrate third-party systems, automate content operations, and extend the platform with custom modules.
examples:
- key_count: 5
  name: Sitefinity CMS List News Items Example
  slug: sitefinity-cms-list-news-items-example
finops:
- has_sources: true
  method: generated
  name: Sitefinity CMS Finops
  primary_unit: ''
  service_category: Digital Experience Platform
  slug: sitefinity-cms-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sitefinity-cms.png
json_schemas:
- name: Sitefinity CMS Content Item
  property_count: 13
  slug: sitefinity-cms-content-item
- name: ContentItem
  property_count: 11
  slug: sitefinity-cms-contentitem
- name: ContentItemListResponse
  property_count: 2
  slug: sitefinity-cms-contentitemlistresponse
- name: ContentOperationRequest
  property_count: 1
  slug: sitefinity-cms-contentoperationrequest
- name: CreateContentItemRequest
  property_count: 5
  slug: sitefinity-cms-createcontentitemrequest
- name: ErrorResponse
  property_count: 1
  slug: sitefinity-cms-errorresponse
json_structures:
- name: Sitefinity CMS Structure
  property_count: 0
  slug: sitefinity-cms-structure
jsonld:
- class_count: 24
  name: Sitefinity Cms Context
  property_count: 2
  slug: sitefinity-cms-context
layout: provider
modified: '2026-05-19'
name: Sitefinity CMS
nav: Providers
network: true
overview: 'Sitefinity CMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Blog Posts API, Events API, News Items API, and 4 more. Tagged areas include Content Management, Headless CMS, .NET, and REST.


  The Sitefinity CMS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sitefinity CMS''s developer surface includes authentication, documentation, developer portal, engineering blog, support, and 15 more developer resources.'
plans:
- name: Sitefinity CMS Plans Pricing
  plan_count: 1
  slug: sitefinity-cms-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Sitefinity CMS Rate Limits
  slug: sitefinity-cms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sitefinity CMS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sitefinity-cms-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Sitefinity CMS API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 3
    warn: 4
  slug: sitefinity-cms-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.38
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 67.6
    developer_ergonomics: 37.2
    discoverability: 58.9
    operational_transparency: 19.0
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sitefinity-cms/sitefinity-cms-2026-06-20T194001.png
security:
- kind: authentication
  name: Sitefinity CMS Authentication
  slug: sitefinity-cms-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sitefinity CMS Domain Security
  slug: sitefinity-cms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sitefinity CMS Vulnerability Disclosure
  slug: sitefinity-cms-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sitefinity CMS Trust Center
  slug: sitefinity-cms-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: sitefinity-cms
tags:
- Content Management
- Headless CMS
- .NET
- REST
website: https://www.progress.com/sitefinity-cms
---
