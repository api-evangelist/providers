---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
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
artifact_total: 23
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
  href: https://artifacts.apis.io/smithsonian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/smithsonian/rules/smithsonian-rules.yml
  title: ''
  type: Spectral
  url: rules/smithsonian-rules.yml
- group: design
  href: https://artifacts.apis.io/smithsonian/rules/smithsonian-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/smithsonian-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/smithsonian/json-ld/smithsonian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smithsonian-context.jsonld
- group: design
  href: https://artifacts.apis.io/smithsonian/vocabulary/smithsonian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smithsonian-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smithsonian/data-model/smithsonian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smithsonian-data-model.yml
- group: design
  href: https://artifacts.apis.io/smithsonian/errors/smithsonian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smithsonian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smithsonian/conformance/smithsonian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smithsonian-conformance.yml
- group: other
  href: https://artifacts.apis.io/smithsonian/hosts/smithsonian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smithsonian-hosts.yml
- group: build
  href: https://artifacts.apis.io/smithsonian/integrations/smithsonian-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smithsonian-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smithsonian/vendors/smithsonian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smithsonian-vendors.yml
- group: build
  href: https://artifacts.apis.io/smithsonian/packages/smithsonian-packages.yml
  title: ''
  type: SDKs
  url: packages/smithsonian-packages.yml
- group: build
  href: https://artifacts.apis.io/smithsonian/packages/smithsonian-packages.yml
  title: ''
  type: Packages
  url: packages/smithsonian-packages.yml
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
coverage:
  checked: '2026-12-11'
  detail: API documentation at https://edan.si.edu/openaccess/apidocs/ is rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://edan.si.edu/openaccess/apidocs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Smithsonian Institution Open Access REST API providing search and retrieval of over 4.7 million digitized objects, images, 3D models, and metadata across 19 museums and research centers. All content is released under CC0 (public domain) and covers art and design, history and culture, and science and technology collections. The API offers endpoints for content lookup, statistical metrics, and powerful search capabilities, enabling developers to integrate rich cultural heritage data into applications, research projects, and educational tools. Access requires a free API key obtained via the Smithsonian Open Access signup portal.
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
- name: ContentResponse
  property_count: 4
  slug: smithsonian-content-response
- name: Smithsonian Search Response
  property_count: 3
  slug: smithsonian-search-response
- name: StatsResponse
  property_count: 3
  slug: smithsonian-stats-response
- name: TermsResponse
  property_count: 3
  slug: smithsonian-terms-response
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


  The Smithsonian Institution catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Smithsonian Institution''s developer surface includes authentication, documentation, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Smithsonian Institution Plans Pricing
  plan_count: 3
  slug: smithsonian-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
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
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Smithsonian Institution API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: smithsonian-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 40.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 70.1
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: content-api
  slug: smithsonian-content-api
  url: https://artifacts.apis.io/smithsonian/skills/smithsonian-content-api.md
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
