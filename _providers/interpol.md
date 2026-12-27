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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Interpol Agentic Access
  operation_count: 9
  slug: interpol-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://ws-public.interpol.int/notices/v1/
  baseurl_source: declared
  description: The Notices API from Interpol — 9 operation(s) for notices.
  name: Interpol Notices API
  slug: interpol-notices-api
artifact_total: 9
collections:
- collection_type: open
  name: Interpol Notices API
  slug: open-interpol-notices-api
- collection_type: open
  name: Interpol Notices API
  slug: open-interpol
common:
- group: commercial
  href: https://artifacts.apis.io/interpol/plans/interpol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/interpol-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/interpol/rate-limits/interpol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/interpol-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/interpol/finops/interpol-finops.yml
  title: ''
  type: FinOps
  url: finops/interpol-finops.yml
- group: other
  href: https://artifacts.apis.io/interpol/capabilities/interpol-capability-edges.yml
  title: Interpol Business Capability Map
  type: CapabilityMap
  url: capabilities/interpol-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/interpol/agentic-access/interpol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/interpol-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/interpol/security/interpol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/interpol-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/interpol
- group: company
  title: ''
  type: Website
  url: https://www.interpol.int/
- group: other
  title: ''
  type: Source
  url: https://github.com/bundesAPI/interpol-api
created: '2024-12-03'
description: INTERPOL (International Criminal Police Organization) is an inter-governmental organization with 196 member countries that helps police worldwide work together to make the world a safer place. INTERPOL exposes a public Notices web service that returns Red, Yellow, and UN Notices data. An OpenAPI description of that service is published by the bundesAPI community and mirrored in this repository.
finops:
- has_sources: false
  method: generated
  name: Interpol Finops
  primary_unit: request
  service_category: API
  slug: interpol-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/interpol.png
layout: provider
modified: '2026-05-19'
name: Interpol
nav: Providers
network: true
overview: 'Interpol publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Notices API. Tagged areas include Federal Government, International, Law Enforcement, Notices, and Police.


  The Interpol catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Interpol Plans Pricing
  plan_count: 3
  slug: interpol-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Interpol Rate Limits
  slug: interpol-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Interpol API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: interpol-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.67
      facet: regulatory
      mean: 13.3
      score: 2.2
      weight: 0.15
    base: 23.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.61
  coverage:
    artifact_dirs: 13
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 50.4
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
    - north-america
  previous_composite: 21.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/interpol/interpol-2026-06-20T183505.png
security:
- kind: domain-security
  name: Interpol Domain Security
  slug: interpol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: interpol
tags:
- Federal Government
- International
- Law Enforcement
- Notices
- Police
website: https://www.interpol.int/
---
