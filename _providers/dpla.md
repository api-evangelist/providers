---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    dynamic_client_registration: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Digital Public Library of America Agentic Access
  operation_count: 8
  slug: dpla-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 1
apis:
- description: Self-service API key registration endpoint that issues free access keys via email. Developers submit their email address via HTTP POST and receive an API key by email. The key is then passed as the ap
  name: DPLA API Key Registration
  slug: api-key-registration
- baseURL: https://api.dp.la/v2
  baseurl_source: declared
  description: API key registration and management
  name: Digital Public Library of America Authentication API
  slug: dpla-authentication-api
- baseURL: https://api.dp.la/v2
  baseurl_source: declared
  description: Search and retrieve cultural heritage item metadata records
  name: Digital Public Library of America Items API
  slug: dpla-items-api
- baseURL: https://api.dp.la/v2
  baseurl_source: declared
  description: Search and retrieve primary source sets (PSS) for education
  name: Digital Public Library of America Primary Source Sets API
  slug: dpla-primary-source-sets-api
- baseURL: https://api.dp.la/v2
  baseurl_source: declared
  description: Utility endpoints for health checks and random item retrieval
  name: Digital Public Library of America Utilities API
  slug: dpla-utilities-api
artifact_total: 17
collections:
- collection_type: open
  name: Digital Public Library of America (DPLA) Authentication API
  slug: open-dpla-authentication-api
- collection_type: open
  name: Digital Public Library of America (DPLA) Authentication Items API
  slug: open-dpla-items-api
- collection_type: open
  name: Digital Public Library of America (DPLA) Authentication Primary Source Sets API
  slug: open-dpla-primary-source-sets-api
- collection_type: open
  name: Digital Public Library of America (DPLA) Authentication Utilities API
  slug: open-dpla-utilities-api
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/dpla/api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/dpla/agentic-access/dpla-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dpla-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dpla/security/dpla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dpla-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dpla/authentication/dpla-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dpla-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://dp.la/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pro.dp.la/developers
- group: docs
  title: ''
  type: Documentation
  url: https://pro.dp.la/developers/api-codex
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dpla
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dpla/api
- group: company
  title: ''
  type: Blog
  url: https://dp.la/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/digital-public-library-of-america
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/dpla
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/dpla/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/dpla/refs/heads/main/plans/plans.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/dpla/refs/heads/main/finops/finops.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/dpla/refs/heads/main/json-ld/context.jsonld
created: '2026-06-13'
description: The Digital Public Library of America (DPLA) provides a free REST API that gives access to metadata for 50 million+ cultural heritage items aggregated from 4,000+ US libraries, archives, and museums. The API supports full-text search, field-specific queries, geographic and date range filtering, faceted browsing, and JSONP callbacks. All results are returned as JSON-LD. API keys are issued free of charge via a self-service email-based registration endpoint. DPLA aggregates contributions from cultural heritage institutions across the United States and makes the combined metadata freely available to researchers, developers, and the public.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dpla.png
jsonld:
- class_count: 47
  name: context Context
  property_count: 0
  slug: context
layout: provider
modified: '2026-06-13'
name: Digital Public Library of America
nav: Providers
network: true
overview: 'Digital Public Library of America publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Items API, Primary Source Sets API, and 2 more. Tagged areas include Cultural Heritage, Library, Archives, Museums, and Open Data.


  The Digital Public Library of America catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Digital Public Library of America''s developer surface includes authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Digital Public Library of America API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 4
  slug: dpla-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 18.4
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -3.42
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 62.4
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dpla/dpla-2026-10-11T184318.png
security:
- kind: authentication
  name: Digital Public Library of America Authentication
  slug: dpla-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Digital Public Library of America Domain Security
  slug: dpla-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dpla
tags:
- Cultural Heritage
- Library
- Archives
- Museums
- Open Data
- Metadata
- Digital Collections
- Public Domain
website: https://dp.la/
---
