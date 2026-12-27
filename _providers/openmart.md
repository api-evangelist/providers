---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.openmart.ai
  baseurl_source: declared
  description: 'The Openmart External API gives programmatic access to Openmart''s local business database: search businesses and brands by keyword, category and location, fetch business records by Openmart ID or Goog'
  name: Openmart External API
  slug: openmart-external-api
- description: A remote Model Context Protocol endpoint on the Openmart API host, advertised by Openmart's OAuth protected-resource metadata and protected by OAuth 2.0 against a Supabase-hosted authorization server;
  name: Openmart MCP Server
  slug: openmart-mcp-server
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/openmart/capabilities/openmart-capability-edges.yml
  title: Openmart Business Capability Map
  type: CapabilityMap
  url: capabilities/openmart-capability-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.openmart.com/industry/media
- group: operate
  href: https://artifacts.apis.io/openmart/rate-limits/openmart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openmart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openmart/plans/openmart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openmart-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openmart/rules/openmart-rules.yml
  title: ''
  type: Spectral
  url: rules/openmart-rules.yml
- group: design
  href: https://artifacts.apis.io/openmart/json-ld/openmart-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openmart-context.jsonld
- group: design
  href: https://artifacts.apis.io/openmart/vocabulary/openmart-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openmart-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openmart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openmart/data-model/openmart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openmart-data-model.yml
- group: design
  href: https://artifacts.apis.io/openmart/conventions/openmart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openmart-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openmart/authentication/openmart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openmart-authentication.yml
- group: design
  href: https://artifacts.apis.io/openmart/lifecycle/openmart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openmart-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openmart/errors/openmart-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/openmart-error-codes.yml
- group: design
  href: https://artifacts.apis.io/openmart/conformance/openmart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openmart-conformance.yml
- group: other
  href: https://artifacts.apis.io/openmart/hosts/openmart-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openmart-hosts.yml
- group: build
  href: https://artifacts.apis.io/openmart/integrations/openmart-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openmart-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openmart/vendors/openmart-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openmart-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openmart/security/openmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmart-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openmart.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.openmart.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.openmart.com/api-docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://app.openmart.com/api-docs/troubleshooting
- group: operate
  title: ''
  type: FAQ
  url: https://www.openmart.com/faqs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openmart.com/#pricing
- group: company
  title: ''
  type: Blog
  url: https://www.openmart.com/blog
- group: company
  title: ''
  type: About
  url: https://www.openmart.com/about-us
- group: start
  title: ''
  type: SignUp
  url: https://app.openmart.com/register
- group: start
  title: ''
  type: Login
  url: https://app.openmart.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openmart.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openmart.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openmartai/
- group: other
  title: ''
  type: X
  url: https://x.com/openmartai
created: '2026-12-09'
description: Openmart is a Y Combinator-backed local business data and intelligence platform that helps go-to-market teams find, qualify and reach local and SMB businesses. Its database of local business records, decision-maker contacts and enrichment (company emails and phones, owner contacts, tech stack detection, annual revenue estimates) is offered through a web app, Openclaw for sales (an AI prospecting agent), a Clay integration and a REST External API at api.openmart.ai authenticated with a Bearer API key.
json_schemas:
- name: GetApiV1BusinessRecordsListGooglePlaceIdResponse
  property_count: 8
  slug: openmart-get-api-v1-business-records-list-google-place-id-response
- name: GetApiV1BusinessRecordsListOpenmartIdResponse
  property_count: 20
  slug: openmart-get-api-v1-business-records-list-openmart-id-response
- name: PostApiV1EnrichCompanyResponse
  property_count: 2
  slug: openmart-post-api-v1-enrich-company-response
- name: PostApiV1SearchResponse
  property_count: 5
  slug: openmart-post-api-v1-search-response
- name: PostApiV1TaskBatchAnnualRevenueResponse
  property_count: 3
  slug: openmart-post-api-v1-task-batch-annual-revenue-response
- name: PostApiV2BrandsSearchRequest
  property_count: 3
  slug: openmart-post-api-v2-brands-search-request
jsonld:
- class_count: 23
  name: Openmart Context
  property_count: 43
  slug: openmart-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.openmart.ai over streamable HTTP requiring OAuth.
  name: Openmart
  slug: openmart
modified: '2026-12-09'
name: Openmart
nav: Providers
network: true
overview: 'Openmart is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including External API, and 1 more. Tagged areas include Company, Local Business Data, Lead Generation, Data Enrichment, and Sales Intelligence.


  The Openmart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Openmart''s developer surface includes authentication, documentation, getting-started guide, support, FAQ, pricing, engineering blog, and 25 more developer resources.'
plans:
- name: Openmart Plans Pricing
  plan_count: 7
  slug: openmart-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: Openmart Rate Limits
  slug: openmart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Openmart API Rules
  rule_count: 42
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 2
  slug: openmart-rules
score:
  band: developing
  composite: 41.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 41.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.86
  coverage:
    artifact_dirs: 26
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 41.3
    discoverability: 66.7
    operational_transparency: 28.6
  previous_composite: 41.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Openmart Authentication
  slug: openmart-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Openmart Domain Security
  slug: openmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: openmart-search-and-fetch-business-records
  slug: openmart-search-and-fetch-business-records
  url: https://artifacts.apis.io/openmart/skills/openmart-search-and-fetch-business-records.md
slug: openmart
tags:
- Company
- Local Business Data
- Lead Generation
- Data Enrichment
- Sales Intelligence
- B2B Data
- Business Search
website: https://www.openmart.com
---
