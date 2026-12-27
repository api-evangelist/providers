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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Freedom of Information Act Agentic Access
  operation_count: 5
  slug: freedom-of-information-act-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.foia.gov
  baseurl_source: declared
  description: Agencies and their FOIA components.
  name: Freedom of Information Act Agency Components API
  slug: freedom-of-information-act-agency-components-api
- baseURL: https://api.foia.gov
  baseurl_source: declared
  description: Portal-to-agency request submission API (implemented by participating agencies at foia-api.agency.gov).
  name: Freedom of Information Act Agency Submission API
  slug: freedom-of-information-act-agency-submission-api
- baseURL: https://api.foia.gov
  baseurl_source: declared
  description: Agency annual FOIA reports as XML.
  name: Freedom of Information Act Annual Reports API
  slug: freedom-of-information-act-annual-reports-api
artifact_total: 14
collections:
- collection_type: open
  name: Freedom of Information Act (FOIA) Agency Components API
  slug: open-freedom-of-information-act-agency-components-api
- collection_type: open
  name: Freedom of Information Act (FOIA) Agency Components Agency Submission API
  slug: open-freedom-of-information-act-agency-submission-api
- collection_type: open
  name: Freedom of Information Act (FOIA) Agency Components Annual Reports API
  slug: open-freedom-of-information-act-annual-reports-api
- collection_type: open
  name: Freedom of Information Act (FOIA) API
  slug: open-freedom-of-information-act
common:
- group: commercial
  href: https://artifacts.apis.io/freedom-of-information-act/plans/freedom-of-information-act-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freedom-of-information-act-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freedom-of-information-act/rate-limits/freedom-of-information-act-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freedom-of-information-act-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freedom-of-information-act/finops/freedom-of-information-act-finops.yml
  title: ''
  type: FinOps
  url: finops/freedom-of-information-act-finops.yml
- group: other
  href: https://artifacts.apis.io/freedom-of-information-act/capabilities/freedom-of-information-act-capability-edges.yml
  title: Freedom of Information Act Business Capability Map
  type: CapabilityMap
  url: capabilities/freedom-of-information-act-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freedom-of-information-act/agentic-access/freedom-of-information-act-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freedom-of-information-act-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freedom-of-information-act/security/freedom-of-information-act-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freedom-of-information-act-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freedom-of-information-act/authentication/freedom-of-information-act-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freedom-of-information-act-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.foia.gov/developer/
- group: company
  title: ''
  type: Website
  url: https://www.foia.gov/
created: '2024-01-01'
description: The Freedom of Information Act (FOIA) API provides access to FOIA request data and related information from federal agencies.
finops:
- has_sources: false
  method: generated
  name: Freedom of Information Act Finops
  primary_unit: request
  service_category: API
  slug: freedom-of-information-act-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freedom-of-information-act.png
layout: provider
modified: '2026-05-19'
name: Freedom of Information Act
nav: Providers
network: true
overview: 'Freedom of Information Act publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agency Components API, Agency Submission API, and Annual Reports API. Tagged areas include Federal Government, FOIA, and Transparency.


  The Freedom of Information Act catalog on APIs.io includes 1 Spectral governance ruleset.


  Freedom of Information Act''s developer surface includes authentication, developer portal, and 7 more developer resources.'
plans:
- name: Freedom of Information Act Plans Pricing
  plan_count: 3
  slug: freedom-of-information-act-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Freedom of Information Act Rate Limits
  slug: freedom-of-information-act-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Freedom of Information Act API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: freedom-of-information-act-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 13.3
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freedom-of-information-act/freedom-of-information-act-2026-06-20T181524.png
security:
- kind: authentication
  name: Freedom of Information Act Authentication
  slug: freedom-of-information-act-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Freedom of Information Act Domain Security
  slug: freedom-of-information-act-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freedom-of-information-act
tags:
- Federal Government
- FOIA
- Transparency
website: https://www.foia.gov/
---
