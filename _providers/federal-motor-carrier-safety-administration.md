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
  name: Federal Motor Carrier Safety Administration Agentic Access
  operation_count: 7
  slug: federal-motor-carrier-safety-administration-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://mobile.fmcsa.dot.gov/qc/services
  baseurl_source: declared
  description: The Carriers API from Federal Motor Carrier Safety Administration — 7 operation(s) for carriers.
  name: Federal Motor Carrier Safety Administration Carriers API
  slug: federal-motor-carrier-safety-administration-carriers-api
artifact_total: 10
collections:
- collection_type: open
  name: Federal Motor Carrier Safety Administration QCMobile Carriers API
  slug: open-federal-motor-carrier-safety-administration-carriers-api
- collection_type: open
  name: Federal Motor Carrier Safety Administration QCMobile API
  slug: open-federal-motor-carrier-safety-administration
common:
- group: other
  href: https://artifacts.apis.io/federal-motor-carrier-safety-administration/capabilities/federal-motor-carrier-safety-administration-capability-edges.yml
  title: Federal Motor Carrier Safety Administration Business Capability Map
  type: CapabilityMap
  url: capabilities/federal-motor-carrier-safety-administration-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/federal-motor-carrier-safety-administration/plans/federal-motor-carrier-safety-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/federal-motor-carrier-safety-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/federal-motor-carrier-safety-administration/rate-limits/federal-motor-carrier-safety-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/federal-motor-carrier-safety-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/federal-motor-carrier-safety-administration/finops/federal-motor-carrier-safety-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/federal-motor-carrier-safety-administration-finops.yml
- group: agent
  href: https://artifacts.apis.io/federal-motor-carrier-safety-administration/agentic-access/federal-motor-carrier-safety-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/federal-motor-carrier-safety-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/federal-motor-carrier-safety-administration/security/federal-motor-carrier-safety-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/federal-motor-carrier-safety-administration-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/federal-motor-carrier-safety-administration/authentication/federal-motor-carrier-safety-administration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/federal-motor-carrier-safety-administration-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fmcsa
- group: company
  title: ''
  type: Website
  url: https://www.fmcsa.dot.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://mobile.fmcsa.dot.gov/QCDevsite/docs/apiAccess
created: '2024-12-03'
description: As the lead federal government agency responsible for regulating and providing safety oversight of commercial motor vehicles (CMVs), FMCSA's mission is to reduce crashes, injuries, and fatalities involving large trucks and buses.
finops:
- has_sources: false
  method: generated
  name: Federal Motor Carrier Safety Administration Finops
  primary_unit: request
  service_category: API
  slug: federal-motor-carrier-safety-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/federal-motor-carrier-safety-administration.png
layout: provider
modified: '2026-05-19'
name: Federal Motor Carrier Safety Administration
nav: Providers
network: true
overview: 'Federal Motor Carrier Safety Administration publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Carriers API. Tagged areas include Federal Government, Safety, and Transportation.


  The Federal Motor Carrier Safety Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  Federal Motor Carrier Safety Administration''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Federal Motor Carrier Safety Administration Plans Pricing
  plan_count: 3
  slug: federal-motor-carrier-safety-administration-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: Federal Motor Carrier Safety Administration Rate Limits
  slug: federal-motor-carrier-safety-administration-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Federal Motor Carrier Safety Administration API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: federal-motor-carrier-safety-administration-rules
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 13.3
      score: 8.9
      weight: 0.15
    base: 25.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.57
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/federal-motor-carrier-safety-administration/federal-motor-carrier-safety-administration-2026-06-20T181123.png
security:
- kind: authentication
  name: Federal Motor Carrier Safety Administration Authentication
  slug: federal-motor-carrier-safety-administration-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Federal Motor Carrier Safety Administration Domain Security
  slug: federal-motor-carrier-safety-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: federal-motor-carrier-safety-administration
tags:
- Federal Government
- Safety
- Transportation
website: https://www.fmcsa.dot.gov/
---
