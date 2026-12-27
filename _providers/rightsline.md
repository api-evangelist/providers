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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Rightsline Agentic Access
  operation_count: 17
  slug: rightsline-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- description: RESTful API for managing rights, licenses, and availability data. Supports creation, retrieval, modification, and deletion of up to 100 records per request. Enables automation of rights tracking, avai
  name: Rightsline Rights API
  slug: rights-api
- description: RESTful API for managing royalties, revenue data, and financial workflows. Supports bulk loading of revenue, sales, and usage data. Enables automation of finance billing requests and royalty calculati
  name: Rightsline Royalties API
  slug: royalties-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Content availability and windowing
  name: Rightsline Availability API
  slug: rightsline-availability-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Content catalog and product management
  name: Rightsline Catalog API
  slug: rightsline-catalog-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Contact and company management
  name: Rightsline Contacts API
  slug: rightsline-contacts-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Master and pick list management
  name: Rightsline Lists API
  slug: rightsline-lists-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Rights and license management
  name: Rightsline Rights API
  slug: rightsline-rights-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Royalty and revenue management
  name: Rightsline Royalties API
  slug: rightsline-royalties-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Template configuration
  name: Rightsline Templates API
  slug: rightsline-templates-api
- baseURL: https://app.rightsline.com/v4
  baseurl_source: declared
  description: Workflow automation and actions
  name: Rightsline Workflows API
  slug: rightsline-workflows-api
artifact_total: 41
collections:
- collection_type: postman
  name: Rightsline Availability API
  slug: postman-rightsline-availability-api
- collection_type: postman
  name: Rightsline Availability Catalog API
  slug: postman-rightsline-catalog-api
- collection_type: postman
  name: Rightsline Availability Contacts API
  slug: postman-rightsline-contacts-api
- collection_type: postman
  name: Rightsline Availability Lists API
  slug: postman-rightsline-lists-api
- collection_type: postman
  name: Rightsline Availability Rights API
  slug: postman-rightsline-rights-api
- collection_type: postman
  name: Rightsline Availability Royalties API
  slug: postman-rightsline-royalties-api
- collection_type: postman
  name: Rightsline Availability Templates API
  slug: postman-rightsline-templates-api
- collection_type: postman
  name: Rightsline Availability Workflows API
  slug: postman-rightsline-workflows-api
- collection_type: open
  name: Rightsline Availability API
  slug: open-rightsline-availability-api
- collection_type: open
  name: Rightsline Availability Catalog API
  slug: open-rightsline-catalog-api
- collection_type: open
  name: Rightsline Availability Contacts API
  slug: open-rightsline-contacts-api
- collection_type: open
  name: Rightsline Availability Lists API
  slug: open-rightsline-lists-api
- collection_type: open
  name: Rightsline Availability Rights API
  slug: open-rightsline-rights-api
- collection_type: open
  name: Rightsline Availability Royalties API
  slug: open-rightsline-royalties-api
- collection_type: open
  name: Rightsline Availability Templates API
  slug: open-rightsline-templates-api
- collection_type: open
  name: Rightsline Availability Workflows API
  slug: open-rightsline-workflows-api
- collection_type: open
  name: Rightsline API
  slug: open-rightsline
common:
- group: commercial
  href: https://artifacts.apis.io/rightsline/plans/rightsline-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rightsline-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rightsline/rate-limits/rightsline-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rightsline-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rightsline/finops/rightsline-finops.yml
  title: ''
  type: FinOps
  url: finops/rightsline-finops.yml
- group: other
  href: https://artifacts.apis.io/rightsline/capabilities/rightsline-capability-edges.yml
  title: Rightsline Business Capability Map
  type: CapabilityMap
  url: capabilities/rightsline-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rightsline/agentic-access/rightsline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rightsline-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rightsline/security/rightsline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightsline-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rightsline/authentication/rightsline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rightsline-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rightsline
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rightsline
- group: company
  title: ''
  type: Website
  url: https://www.rightsline.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.rightsline.com/
- group: start
  title: ''
  type: Portal
  url: https://app.rightsline.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://postman.rightsline.com/
- group: auth
  title: ''
  type: Authentication
  url: https://api-docs.rightsline.com/authentication/user-permissions
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.rightsline.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.rightsline.com/resources/api-integration/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightsline.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rightsline.com/privacy-policy/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/rightsline/refs/heads/main/openapi/rightsline-openapi.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/rightsline/refs/heads/main/rules/rightsline-rules.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rightsline/refs/heads/main/json-schema/rightsline-right-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rightsline/refs/heads/main/json-schema/rightsline-royalty-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rightsline/refs/heads/main/json-ld/rightsline-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rightsline/refs/heads/main/vocabulary/rightsline-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://api-docs.rightsline.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/rightsline/terms/rightsline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rightsline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rightsline/privacy/rightsline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rightsline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rightsline/eligibility/rightsline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rightsline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rightsline/ai-preferences/rightsline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rightsline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rightsline/data-license/rightsline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rightsline-data-license.yml
created: '2025-02-08'
description: Rightsline is the leading rights and royalties software platform for media, entertainment, and content businesses. Its REST API enables real-time integration of contacts, product catalogs, revenue data, and workflow automation for rights tracking, availability, royalty calculations, and vendor delivery across the content lifecycle.
examples:
- key_count: 2
  name: Rightsline Check Availability Example
  slug: rightsline-check-availability-example
- key_count: 2
  name: Rightsline List Rights Example
  slug: rightsline-list-rights-example
finops:
- has_sources: false
  method: generated
  name: Rightsline Finops
  primary_unit: request
  service_category: API
  slug: rightsline-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rightsline.png
json_schemas:
- name: Rightsline Right
  property_count: 11
  slug: rightsline-right
- name: Rightsline Royalty
  property_count: 8
  slug: rightsline-royalty
json_structures:
- name: Rightsline Right Structure
  property_count: 0
  slug: rightsline-right-structure
jsonld:
- class_count: 35
  name: Rightsline Context
  property_count: 0
  slug: rightsline-context
layout: provider
modified: '2026-05-19'
name: Rightsline
nav: Providers
network: true
overview: 'Rightsline publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Rights API, Royalties API, Availability API, and 7 more. Tagged areas include Content Management, Entertainment, Media, Rights Management, and Royalties.


  The Rightsline catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Rightsline''s developer surface includes authentication, documentation, developer portal, getting-started guide, engineering blog, and 25 more developer resources.'
plans:
- name: Rightsline Plans Pricing
  plan_count: 3
  slug: rightsline-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Rightsline Rate Limits
  slug: rightsline-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rightsline — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rightsline-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 11
  extends: []
  name: Rightsline API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 6
  slug: rightsline-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.18
  coverage:
    artifact_dirs: 30
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 9.8
    contract_quality: 62.2
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rightsline/rightsline-2026-06-20T193119.png
security:
- kind: authentication
  name: Rightsline Authentication
  slug: rightsline-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rightsline Domain Security
  slug: rightsline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rightsline
tags:
- Content Management
- Entertainment
- Media
- Rights Management
- Royalties
website: https://www.rightsline.com
---
