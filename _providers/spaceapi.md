---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SpaceAPI Agentic Access
  operation_count: 1
  slug: spaceapi-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://collector.spaceapi.io
  baseurl_source: declared
  description: SpaceAPI directory listing operations
  name: SpaceAPI Directory API
  slug: spaceapi-directory-api
artifact_total: 14
collections:
- collection_type: open
  name: SpaceAPI Collector
  slug: open-spaceapi-collector
- collection_type: open
  name: SpaceAPI Collector Directory API
  slug: open-spaceapi-directory-api
common:
- group: commercial
  href: https://artifacts.apis.io/spaceapi/plans/spaceapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spaceapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spaceapi/rate-limits/spaceapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spaceapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spaceapi/finops/spaceapi-finops.yml
  title: ''
  type: FinOps
  url: finops/spaceapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/spaceapi/agentic-access/spaceapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spaceapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spaceapi/security/spaceapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spaceapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spaceapi.io
- group: docs
  title: ''
  type: Documentation
  url: https://spaceapi.io/how-to-use/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SpaceApi
- group: other
  title: ''
  type: Directory
  url: https://directory.spaceapi.io/
created: '2024-11-07'
description: SpaceAPI is an open standard for hackerspaces, makerspaces, fablabs, and similar community spaces to publish real-time information about their spaces in a machine-readable JSON format. It provides a central directory (collector) that aggregates endpoints from participating spaces around the world, enabling applications to discover and display space status, location, contact, and operational information.
examples:
- key_count: 4
  name: SpaceAPI List Spaces Example
  slug: spaceapi-list-spaces-example
finops:
- has_sources: false
  method: generated
  name: SpaceAPI Finops
  primary_unit: request
  service_category: API
  slug: spaceapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spaceapi.png
json_schemas:
- name: SpaceAPI Directory Entry
  property_count: 1
  slug: spaceapi-directory-entry
json_structures:
- name: SpaceAPI Directory Entry Structure
  property_count: 0
  slug: spaceapi-directory-entry-structure
jsonld:
- class_count: 8
  name: Spaceapi Context
  property_count: 7
  slug: spaceapi-context
layout: provider
modified: '2026-05-19'
name: SpaceAPI
nav: Providers
network: true
overview: 'SpaceAPI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Directory API. Tagged areas include Co-Working, Event Spaces, Maker Spaces, Hackerspaces, and Community.


  The SpaceAPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SpaceAPI''s developer surface includes documentation, GitHub presence, and 7 more developer resources.'
plans:
- name: SpaceAPI Plans Pricing
  plan_count: 3
  slug: spaceapi-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: SpaceAPI Rate Limits
  slug: spaceapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: SpaceAPI — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: spaceapi-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: SpaceAPI API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: spaceapi-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 31.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.0
  coverage:
    artifact_dirs: 17
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 59.9
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/spaceapi/spaceapi-2026-10-11T130125.png
security:
- kind: domain-security
  name: SpaceAPI Domain Security
  slug: spaceapi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: spaceapi
tags:
- Co-Working
- Event Spaces
- Maker Spaces
- Hackerspaces
- Community
- Open Standard
website: https://spaceapi.io
---
