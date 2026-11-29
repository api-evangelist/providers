---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenFEMA Agentic Access
  operation_count: 9
  slug: fema-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Self-describing metadata - dataset list and data dictionaries.
  name: OpenFEMA Catalog API
  slug: fema-catalog-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Federally declared disasters.
  name: OpenFEMA Disaster Declarations API
  slug: fema-disaster-declarations-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: Hazard Mitigation Assistance (HMA) grant program data.
  name: OpenFEMA Hazard Mitigation API
  slug: fema-hazard-mitigation-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: Integrated Public Alert and Warning System archived alerts.
  name: OpenFEMA IPAWS API
  slug: fema-ipaws-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: National Flood Insurance Program redacted policy and claims data.
  name: OpenFEMA NFIP API
  slug: fema-nfip-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  description: FEMA Public Assistance (PA) grant program data.
  name: OpenFEMA Public Assistance API
  slug: fema-public-assistance-api
- baseURL: https://www.fema.gov/api/open/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Per-disaster financial summary totals from NEMIS.
  name: OpenFEMA Web Disaster Summaries API
  slug: fema-web-disaster-summaries-api
artifact_total: 19
collections:
- collection_type: open
  name: OpenFEMA Catalog API
  slug: open-fema-catalog-api
- collection_type: open
  name: OpenFEMA Catalog Disaster Declarations API
  slug: open-fema-disaster-declarations-api
- collection_type: open
  name: OpenFEMA Catalog Hazard Mitigation API
  slug: open-fema-hazard-mitigation-api
- collection_type: open
  name: OpenFEMA Catalog IPAWS API
  slug: open-fema-ipaws-api
- collection_type: open
  name: OpenFEMA Catalog NFIP API
  slug: open-fema-nfip-api
- collection_type: open
  name: OpenFEMA Catalog Public Assistance API
  slug: open-fema-public-assistance-api
- collection_type: open
  name: OpenFEMA Catalog Web Disaster Summaries API
  slug: open-fema-web-disaster-summaries-api
- collection_type: open
  name: OpenFEMA API
  slug: open-fema
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fema.gov/about/news-multimedia/blog
- group: other
  href: https://artifacts.apis.io/fema/capabilities/fema-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fema-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fema/agentic-access/fema-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fema-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fema/security/fema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fema-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fema.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fema.gov/about/openfema/api
- group: operate
  href: https://artifacts.apis.io/fema/rate-limits/fema-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fema-rate-limits.yml
created: '2026-07-03'
description: OpenFEMA is FEMA's open data platform, publishing free, public, machine-readable datasets on disaster declarations, public assistance grants, hazard mitigation projects, the National Flood Insurance Program (NFIP), and emergency alerting through a read-only RESTful API. The API uses OData-style query string parameters ($filter, $select, $top, $skip, $orderby) over individually versioned dataset endpoints, requires no API key or subscription, and returns JSON, CSV, or Parquet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fema.png
layout: provider
modified: '2026-10-06'
name: OpenFEMA
nav: Providers
network: true
overview: 'OpenFEMA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Catalog API, Disaster Declarations API, Hazard Mitigation API, and 4 more. Tagged areas include Government, Open Data, Emergency Management, Disaster, and FEMA.


  The OpenFEMA catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenFEMA''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 5
  name: OpenFEMA Rate Limits
  slug: fema-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: OpenFEMA API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: fema-rules
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.8
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 47.3
    developer_ergonomics: 19.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 22.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fema/fema-2026-10-11T185531.png
security:
- kind: domain-security
  name: OpenFEMA Domain Security
  slug: fema-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fema
tags:
- Government
- Open Data
- Emergency Management
- Disaster
- FEMA
- Public Safety
website: https://www.fema.gov/
---
