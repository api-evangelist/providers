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
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 17.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FVAP.gov Agentic Access
  operation_count: 6
  slug: fvapgov-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://www.fvap.gov
  baseurl_source: spec
  description: State-specific ballot rules (FPCA, FWAB, VBR).
  name: FVAP.gov Ballot Rules API
  slug: fvapgov-ballot-rules-api
- baseURL: https://www.fvap.gov
  baseurl_source: spec
  description: Election deadlines for a jurisdiction.
  name: FVAP.gov Deadline Dates API
  slug: fvapgov-deadline-dates-api
- baseURL: https://www.fvap.gov
  baseurl_source: spec
  description: Local election office contact information.
  name: FVAP.gov Election Offices API
  slug: fvapgov-election-offices-api
- baseURL: https://www.fvap.gov
  baseurl_source: spec
  description: Combined electronic Voting Assistance Guide.
  name: FVAP.gov eVAG API
  slug: fvapgov-evag-api
- baseURL: https://www.fvap.gov
  baseurl_source: spec
  description: General voting information for a jurisdiction.
  name: FVAP.gov Important Info API
  slug: fvapgov-important-info-api
- baseURL: https://www.fvap.gov
  baseurl_source: spec
  description: XML schema definition.
  name: FVAP.gov Schema API
  slug: fvapgov-schema-api
artifact_total: 20
collections:
- collection_type: open
  name: FVAP.gov XML Ballot Rules API
  slug: open-fvapgov-ballot-rules-api
- collection_type: open
  name: FVAP.gov XML Ballot Rules Deadline Dates API
  slug: open-fvapgov-deadline-dates-api
- collection_type: open
  name: FVAP.gov XML Ballot Rules Election Offices API
  slug: open-fvapgov-election-offices-api
- collection_type: open
  name: FVAP.gov XML Ballot Rules eVAG API
  slug: open-fvapgov-evag-api
- collection_type: open
  name: FVAP.gov XML Ballot Rules Important Info API
  slug: open-fvapgov-important-info-api
- collection_type: open
  name: FVAP.gov XML Ballot Rules Schema API
  slug: open-fvapgov-schema-api
- collection_type: open
  name: FVAP.gov XML API
  slug: open-fvapgov-xml-api
common:
- group: commercial
  href: https://artifacts.apis.io/fvapgov/plans/fvapgov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fvapgov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fvapgov/rate-limits/fvapgov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fvapgov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fvapgov/finops/fvapgov-finops.yml
  title: ''
  type: FinOps
  url: finops/fvapgov-finops.yml
- group: other
  href: https://artifacts.apis.io/fvapgov/capabilities/fvapgov-capability-edges.yml
  title: FVAP.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/fvapgov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fvapgov/agentic-access/fvapgov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fvapgov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fvapgov/security/fvapgov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fvapgov-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fvap.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fvap.gov/xml-api
- group: docs
  href: https://artifacts.apis.io/fvapgov/json-schema/fvapgov-evag-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fvapgov-evag-schema.json
- group: company
  title: ''
  type: Blog
  url: https://www.fvap.gov
created: '2024-03-30'
description: Federal Voting Assistance Program (FVAP) publishes XML feeds of voter information by U.S. state and territory, including important info, deadline dates, ballot rules, and election offices, plus a combined electronic Voting Assistance Guide (eVAG).
finops:
- has_sources: false
  method: generated
  name: FVAP.gov Finops
  primary_unit: request
  service_category: API
  slug: fvapgov-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fvapgov.png
json_schemas:
- name: FVAP eVAG
  property_count: 4
  slug: fvapgov-evag
layout: provider
modified: '2026-05-19'
name: FVAP.gov
nav: Providers
network: true
overview: 'FVAP.gov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ballot Rules API, Deadline Dates API, Election Offices API, and 3 more. Tagged areas include Government and Voting.


  The FVAP.gov catalog on APIs.io includes 1 Spectral governance ruleset.


  FVAP.gov''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: FVAP.gov Plans Pricing
  plan_count: 3
  slug: fvapgov-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: FVAP.gov Rate Limits
  slug: fvapgov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FVAP.gov — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fvapgov-jsonschema-spectral-rules
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 20.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.3
    catalog_earned_first_party: 0.0
    catalog_gap: 78.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 47.7
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 7.1
  previous_composite: 19.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fvapgov/fvapgov-2026-06-20T181628.png
security:
- kind: domain-security
  name: FVAP.gov Domain Security
  slug: fvapgov-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: fvapgov
tags:
- Government
- Voting
website: https://www.fvap.gov/
---
