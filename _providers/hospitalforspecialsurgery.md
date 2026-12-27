---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hospitalforspecialsurgery Agentic Access
  operation_count: 17
  slug: hospitalforspecialsurgery-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- description: The Articles API from Hospitalforspecialsurgery, for articles.
  name: Hospitalforspecialsurgery Articles API
  slug: hospitalforspecialsurgery-articles-api
- description: The Conditions API from Hospitalforspecialsurgery, for conditions.
  name: Hospitalforspecialsurgery Conditions API
  slug: hospitalforspecialsurgery-conditions-api
- description: The Departments API from Hospitalforspecialsurgery, for departments.
  name: Hospitalforspecialsurgery Departments API
  slug: hospitalforspecialsurgery-departments-api
- description: The Locations API from Hospitalforspecialsurgery, for locations.
  name: Hospitalforspecialsurgery Locations API
  slug: hospitalforspecialsurgery-locations-api
- description: The Patient Stories API from Hospitalforspecialsurgery, for patient stories.
  name: Hospitalforspecialsurgery Patient Stories API
  slug: hospitalforspecialsurgery-patient-stories-api
- description: The Providers API from Hospitalforspecialsurgery, for providers.
  name: Hospitalforspecialsurgery Providers API
  slug: hospitalforspecialsurgery-providers-api
- description: The Search API from Hospitalforspecialsurgery, for search.
  name: Hospitalforspecialsurgery Search API
  slug: hospitalforspecialsurgery-search-api
- description: The System API from Hospitalforspecialsurgery, for system.
  name: Hospitalforspecialsurgery System API
  slug: hospitalforspecialsurgery-system-api
- description: The Treatments API from Hospitalforspecialsurgery, for treatments.
  name: Hospitalforspecialsurgery Treatments API
  slug: hospitalforspecialsurgery-treatments-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/hospitalforspecialsurgery/hosts/hospitalforspecialsurgery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hospitalforspecialsurgery-hosts.yml
- group: other
  href: https://artifacts.apis.io/hospitalforspecialsurgery/vendors/hospitalforspecialsurgery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hospitalforspecialsurgery-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hospitalforspecialsurgery/security/hospitalforspecialsurgery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hospitalforspecialsurgery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/hospitalforspecialsurgery
created: '2026-12-03'
description: 'Hospitalforspecialsurgery is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: ArticleResponse
  property_count: 20
  slug: hospitalforspecialsurgery-article-response
- name: ConditionResponse
  property_count: 22
  slug: hospitalforspecialsurgery-condition-response
- name: DepartmentResponse
  property_count: 20
  slug: hospitalforspecialsurgery-department-response
- name: PatientStoryResponse
  property_count: 21
  slug: hospitalforspecialsurgery-patient-story-response
- name: ProviderResponse
  property_count: 32
  slug: hospitalforspecialsurgery-provider-response
- name: TreatmentResponse
  property_count: 19
  slug: hospitalforspecialsurgery-treatment-response
jsonld:
- class_count: 33
  name: Hospitalforspecialsurgery Context
  property_count: 91
  slug: hospitalforspecialsurgery-context
layout: provider
modified: '2026-12-03'
name: Hospitalforspecialsurgery
nav: Providers
network: true
overview: 'Hospitalforspecialsurgery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Articles API, Conditions API, Departments API, and 6 more. Tagged areas include Company.


  The Hospitalforspecialsurgery catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Hospitalforspecialsurgery API Rules
  rule_count: 36
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 1
  slug: hospitalforspecialsurgery-rules
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 18.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 19
    catalog_earned: 30.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 50.3
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 17.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hospitalforspecialsurgery/hospitalforspecialsurgery-2026-12-08T215053.png
security:
- kind: domain-security
  name: Hospitalforspecialsurgery Domain Security
  slug: hospitalforspecialsurgery-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hospitalforspecialsurgery
tags:
- Company
website: https://equityzen.com/company/hospitalforspecialsurgery
---
