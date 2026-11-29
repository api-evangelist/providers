---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Smithsonian Institution Agentic Access
  operation_count: 5
  slug: smithsonian-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.si.edu/openaccess/api/v1.0
  baseurl_source: declared
  description: Retrieve individual collection objects by ID or URL
  name: Smithsonian Institution Content API
  slug: smithsonian-content-api
- baseURL: https://api.si.edu/openaccess/api/v1.0
  baseurl_source: declared
  description: Statistics about CC0 objects and media
  name: Smithsonian Institution Metrics API
  slug: smithsonian-metrics-api
- baseURL: https://api.si.edu/openaccess/api/v1.0
  baseurl_source: declared
  description: Search across Smithsonian collections
  name: Smithsonian Institution Search API
  slug: smithsonian-search-api
artifact_total: 18
collections:
- collection_type: open
  name: Smithsonian Open Access content API
  slug: open-smithsonian-content-api
- collection_type: open
  name: Smithsonian Open Access content metrics API
  slug: open-smithsonian-metrics-api
- collection_type: open
  name: Smithsonian Open Access content search API
  slug: open-smithsonian-search-api
common:
- group: agent
  href: https://artifacts.apis.io/smithsonian/agentic-access/smithsonian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smithsonian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smithsonian/security/smithsonian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smithsonian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smithsonian/authentication/smithsonian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smithsonian-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.si.edu
- group: docs
  title: ''
  type: Documentation
  url: https://edan.si.edu/openaccess/apidocs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Smithsonian
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smithsonian-institution
- group: company
  title: ''
  type: Blog
  url: https://www.si.edu/openaccess
- group: commercial
  title: ''
  type: Pricing
  url: https://api.data.gov/signup/
- group: operate
  title: ''
  type: StatusPage
  url: https://api.data.gov/
- group: other
  title: ''
  type: X
  url: https://twitter.com/smithsonian
- group: commercial
  href: https://artifacts.apis.io/smithsonian/plans/smithsonian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smithsonian-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smithsonian/rate-limits/smithsonian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smithsonian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smithsonian/finops/smithsonian-finops.yml
  title: ''
  type: FinOps
  url: finops/smithsonian-finops.yml
created: '2026-06-13'
description: Smithsonian Institution Open Access REST API providing search and retrieval of over 4.7 million digitized objects, images, 3D models, and metadata across 19 museums and research centers. All content is released under CC0 (public domain) and covers art and design, history and culture, and science and technology collections.
examples:
- key_count: 4
  name: Smithsonian Institution Content Response Example
  slug: smithsonian-content-response-example
- key_count: 3
  name: Smithsonian Institution Search Response Example
  slug: smithsonian-search-response-example
finops:
- has_sources: false
  method: generated
  name: Smithsonian Institution Finops
  primary_unit: ''
  service_category: ''
  slug: smithsonian-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smithsonian.png
json_schemas:
- name: Smithsonian Collection Object
  property_count: 12
  slug: smithsonian-collection-object
- name: Smithsonian Search Response
  property_count: 3
  slug: smithsonian-search-response
jsonld:
- class_count: 5
  name: Smithsonian Context
  property_count: 39
  slug: smithsonian-context
layout: provider
modified: '2026-06-13'
name: Smithsonian Institution
nav: Providers
network: true
overview: 'Smithsonian Institution publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Content API, Metrics API, and Search API. Tagged areas include Museums, Open Access, Cultural Heritage, Collection, and Image.


  The Smithsonian Institution catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Smithsonian Institution''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Smithsonian Institution Plans Pricing
  plan_count: 3
  slug: smithsonian-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Smithsonian Institution Rate Limits
  slug: smithsonian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Smithsonian Institution — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: smithsonian-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 33.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 63.5
    developer_ergonomics: 23.8
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 33.2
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
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/smithsonian/smithsonian-2026-06-20T194054.png
security:
- kind: authentication
  name: Smithsonian Institution Authentication
  slug: smithsonian-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Smithsonian Institution Domain Security
  slug: smithsonian-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: smithsonian
tags:
- Museums
- Open Access
- Cultural Heritage
- Collection
- Image
- 3D Models
- Public Domain
- CC0
website: https://www.si.edu
---
