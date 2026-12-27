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
  name: OpenFEC Agentic Access
  operation_count: 15
  slug: open-fec-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Candidate API from OpenFEC — 3 operation(s) for candidate.
  name: OpenFEC Candidate API
  slug: open-fec-candidate-api
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Candidates API from OpenFEC — 2 operation(s) for candidates.
  name: OpenFEC Candidates API
  slug: open-fec-candidates-api
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Committee API from OpenFEC — 2 operation(s) for committee.
  name: OpenFEC Committee API
  slug: open-fec-committee-api
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Committees API from OpenFEC — 1 operation(s) for committees.
  name: OpenFEC Committees API
  slug: open-fec-committees-api
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Elections API from OpenFEC — 1 operation(s) for elections.
  name: OpenFEC Elections API
  slug: open-fec-elections-api
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Filings API from OpenFEC — 1 operation(s) for filings.
  name: OpenFEC Filings API
  slug: open-fec-filings-api
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Names API from OpenFEC — 2 operation(s) for names.
  name: OpenFEC Names API
  slug: open-fec-names-api
- baseURL: https://api.open.fec.gov/v1
  baseurl_source: declared
  description: The Schedules API from OpenFEC — 3 operation(s) for schedules.
  name: OpenFEC Schedules API
  slug: open-fec-schedules-api
artifact_total: 24
collections:
- collection_type: open
  name: OpenFEC Candidate API
  slug: open-open-fec-candidate-api
- collection_type: open
  name: OpenFEC Candidate Candidates API
  slug: open-open-fec-candidates-api
- collection_type: open
  name: OpenFEC Candidate Committee API
  slug: open-open-fec-committee-api
- collection_type: open
  name: OpenFEC Candidate Committees API
  slug: open-open-fec-committees-api
- collection_type: open
  name: OpenFEC Candidate Elections API
  slug: open-open-fec-elections-api
- collection_type: open
  name: OpenFEC Candidate Filings API
  slug: open-open-fec-filings-api
- collection_type: open
  name: OpenFEC Candidate Names API
  slug: open-open-fec-names-api
- collection_type: open
  name: OpenFEC Candidate Schedules API
  slug: open-open-fec-schedules-api
- collection_type: open
  name: OpenFEC API
  slug: open-open-fec
common:
- group: commercial
  href: https://artifacts.apis.io/open-fec/plans/open-fec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-fec-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-fec/rate-limits/open-fec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-fec-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-fec/finops/open-fec-finops.yml
  title: ''
  type: FinOps
  url: finops/open-fec-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fec.gov/updates/
- group: other
  href: https://artifacts.apis.io/open-fec/capabilities/open-fec-capability-edges.yml
  title: OpenFEC Business Capability Map
  type: CapabilityMap
  url: capabilities/open-fec-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/open-fec/agentic-access/open-fec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/open-fec-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/open-fec/security/open-fec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-fec-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/open-fec/authentication/open-fec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/open-fec-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fecgov
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/federal-election-commission
- group: company
  title: ''
  type: Website
  url: https://www.fec.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://api.open.fec.gov/developers/
created: '2024-03-30'
description: The Federal Election Commission (FEC) API is a RESTful web service supporting full-text and field-specific searches on FEC data. Bulk downloads are available on the current site. Information is tied to the underlying forms by file ID and image ID. Data are updated nightly.
finops:
- has_sources: false
  method: generated
  name: OpenFEC Finops
  primary_unit: request
  service_category: API
  slug: open-fec-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-fec.png
layout: provider
modified: '2026-10-06'
name: OpenFEC
nav: Providers
network: true
overview: 'OpenFEC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Candidate API, Candidates API, Committee API, and 5 more. Tagged areas include Campaign Finance, Elections, FEC, Federal, and Government.


  The OpenFEC catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenFEC''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: OpenFEC Plans Pricing
  plan_count: 3
  slug: open-fec-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: OpenFEC Rate Limits
  slug: open-fec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: OpenFEC API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: open-fec-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 13.3
      score: 8.9
      weight: 0.15
    base: 28.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.52
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/open-fec/open-fec-2026-06-20T190743.png
security:
- kind: authentication
  name: OpenFEC Authentication
  slug: open-fec-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenFEC Domain Security
  slug: open-fec-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: open-fec
tags:
- Campaign Finance
- Elections
- FEC
- Federal
- Government
website: https://www.fec.gov/
---
