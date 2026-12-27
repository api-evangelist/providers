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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: US House of Representatives Agentic Access
  operation_count: 19
  slug: us-house-of-representatives-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: ProPublica's Congress API provides access to detailed congressional data including member profiles, voting records, bill sponsorship, and committee activity. This third-party API aggregates and enrich
  name: ProPublica Congress API
  slug: propublica-congress-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: spec
  description: Legislative bills and resolutions
  name: US House of Representatives Bills API
  slug: us-house-of-representatives-bills-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: spec
  description: Congressional committees
  name: US House of Representatives Committees API
  slug: us-house-of-representatives-committees-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: spec
  description: Members of Congress
  name: US House of Representatives Members API
  slug: us-house-of-representatives-members-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: spec
  description: Presidential nominations
  name: US House of Representatives Nominations API
  slug: us-house-of-representatives-nominations-api
- baseURL: https://api.congress.gov/v3
  baseurl_source: spec
  description: International treaties
  name: US House of Representatives Treaties API
  slug: us-house-of-representatives-treaties-api
artifact_total: 26
collections:
- collection_type: open
  name: Congress.gov API
  slug: open-congress-gov-api
- collection_type: open
  name: Congress.gov Bills API
  slug: open-us-house-of-representatives-bills-api
- collection_type: open
  name: Congress.gov Bills Committees API
  slug: open-us-house-of-representatives-committees-api
- collection_type: open
  name: Congress.gov Bills Members API
  slug: open-us-house-of-representatives-members-api
- collection_type: open
  name: Congress.gov Bills Nominations API
  slug: open-us-house-of-representatives-nominations-api
- collection_type: open
  name: Congress.gov Bills Treaties API
  slug: open-us-house-of-representatives-treaties-api
common:
- group: commercial
  href: https://artifacts.apis.io/us-house-of-representatives/plans/us-house-of-representatives-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-house-of-representatives-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-house-of-representatives/rate-limits/us-house-of-representatives-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-house-of-representatives-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-house-of-representatives/finops/us-house-of-representatives-finops.yml
  title: ''
  type: FinOps
  url: finops/us-house-of-representatives-finops.yml
- group: other
  href: https://artifacts.apis.io/us-house-of-representatives/capabilities/us-house-of-representatives-capability-edges.yml
  title: US House of Representatives Business Capability Map
  type: CapabilityMap
  url: capabilities/us-house-of-representatives-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/us-house-of-representatives/agentic-access/us-house-of-representatives-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/us-house-of-representatives-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/us-house-of-representatives/security/us-house-of-representatives-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/us-house-of-representatives-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/us-house-of-representatives/security/us-house-of-representatives-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-house-of-representatives-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/us-house-of-representatives/authentication/us-house-of-representatives-authentication.yml
  title: ''
  type: Authentication
  url: authentication/us-house-of-representatives-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/u-s-house-of-representatives
- group: build
  title: ''
  type: Integrations
  url: https://www.loc.gov/apps
created: '2024-12-03'
description: The United States House of Representatives is one of the two chambers of the United States Congress, with the other being the Senate. Its main function is to pass federal legislation, which must then be approved by the Senate before it can become law. The House also has the power to impeach government officials, including the President, and to initiate revenue-related bills. Congressional data is made available through the Congress.gov API, a REST API maintained by the Library of Congress that provides access to bills, members, committees, amendments, nominations, and treaties.
examples:
- key_count: 3
  name: Congress Gov List Bills Example
  slug: congress-gov-list-bills-example
finops:
- has_sources: false
  method: generated
  name: US House of Representatives Finops
  primary_unit: request
  service_category: API
  slug: us-house-of-representatives-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-house-of-representatives.png
json_schemas:
- name: Congress.gov Bill
  property_count: 14
  slug: congress-gov-bill
- name: Congress.gov Member
  property_count: 18
  slug: congress-gov-member
json_structures:
- name: Congress Gov Bill Structure
  property_count: 0
  slug: congress-gov-bill-structure
jsonld:
- class_count: 26
  name: Us House Of Representatives Context
  property_count: 5
  slug: us-house-of-representatives-context
layout: provider
modified: '2026-05-19'
name: US House of Representatives
nav: Providers
network: true
overview: 'US House of Representatives publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bills API, Committees API, Members API, and 3 more. Tagged areas include Federal Government, Legislation, Congress, Legislative, and Bills.


  The US House of Representatives catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  US House of Representatives'' developer surface includes authentication and 9 more developer resources.'
plans:
- name: US House of Representatives Plans Pricing
  plan_count: 3
  slug: us-house-of-representatives-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: US House of Representatives Rate Limits
  slug: us-house-of-representatives-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: US House of Representatives — congress gov api rules
  rule_count: 11
  severity_counts:
    error: 1
    hint: 0
    info: 4
    warn: 6
  slug: congress-gov-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US House of Representatives — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-house-of-representatives-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 13.3
      score: 23.5
      weight: 0.15
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.29
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/us-house-of-representatives/us-house-of-representatives-2026-06-20T200622.png
security:
- kind: authentication
  name: US House of Representatives Authentication
  slug: us-house-of-representatives-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: US House of Representatives Domain Security
  slug: us-house-of-representatives-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: US House of Representatives Vulnerability Disclosure
  slug: us-house-of-representatives-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: us-house-of-representatives
tags:
- Federal Government
- Legislation
- Congress
- Legislative
- Bills
- Members
- Committees
---
