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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
  score: 19.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Federal Emergency Management Agency Agentic Access
  operation_count: 11
  slug: federal-emergency-management-agency-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://www.fema.gov/api/open
  baseurl_source: declared
  conformant_ops: 0
  description: Public, individual, and hazard mitigation assistance
  name: Federal Emergency Management Agency Assistance API
  slug: federal-emergency-management-agency-assistance-api
- baseURL: https://www.fema.gov/api/open
  baseurl_source: declared
  conformant_ops: 0
  description: Disaster declarations and summaries
  name: Federal Emergency Management Agency Disasters API
  slug: federal-emergency-management-agency-disasters-api
- baseURL: https://www.fema.gov/api/open
  baseurl_source: declared
  conformant_ops: 0
  description: API and dataset metadata
  name: Federal Emergency Management Agency Metadata API
  slug: federal-emergency-management-agency-metadata-api
- baseURL: https://www.fema.gov/api/open
  baseurl_source: declared
  conformant_ops: 0
  description: National Flood Insurance Program data
  name: Federal Emergency Management Agency NFIP API
  slug: federal-emergency-management-agency-nfip-api
artifact_total: 16
collections:
- collection_type: open
  name: OpenFEMA Assistance API
  slug: open-federal-emergency-management-agency-assistance-api
- collection_type: open
  name: OpenFEMA Assistance Disasters API
  slug: open-federal-emergency-management-agency-disasters-api
- collection_type: open
  name: OpenFEMA Assistance Metadata API
  slug: open-federal-emergency-management-agency-metadata-api
- collection_type: open
  name: OpenFEMA Assistance NFIP API
  slug: open-federal-emergency-management-agency-nfip-api
- collection_type: open
  name: OpenFEMA API
  slug: open-openfema
common:
- group: commercial
  href: https://artifacts.apis.io/federal-emergency-management-agency/plans/federal-emergency-management-agency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/federal-emergency-management-agency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/federal-emergency-management-agency/rate-limits/federal-emergency-management-agency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/federal-emergency-management-agency-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/federal-emergency-management-agency/finops/federal-emergency-management-agency-finops.yml
  title: ''
  type: FinOps
  url: finops/federal-emergency-management-agency-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fema.gov/about/news-multimedia/blog
- group: other
  href: https://artifacts.apis.io/federal-emergency-management-agency/capabilities/federal-emergency-management-agency-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/federal-emergency-management-agency-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/federal-emergency-management-agency/agentic-access/federal-emergency-management-agency-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/federal-emergency-management-agency-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/federal-emergency-management-agency/security/federal-emergency-management-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/federal-emergency-management-agency-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FEMA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fema
- group: company
  title: ''
  type: Website
  url: https://www.fema.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fema.gov/about/openfema/api
created: '2024-12-03'
description: The Federal Emergency Management Agency (FEMA) coordinates the federal government's role in preparing for, preventing, mitigating, responding to, and recovering from disasters. The OpenFEMA program provides programmatic access to disaster declarations, public assistance, individual assistance, hazard mitigation, and National Flood Insurance Program (NFIP) data.
examples:
- key_count: 19
  name: Disaster Declaration
  slug: disaster-declaration
finops:
- has_sources: false
  method: generated
  name: Federal Emergency Management Agency Finops
  primary_unit: request
  service_category: API
  slug: federal-emergency-management-agency-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/federal-emergency-management-agency.png
layout: provider
modified: '2026-10-06'
name: Federal Emergency Management Agency
nav: Providers
network: true
overview: 'Federal Emergency Management Agency publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Assistance API, Disasters API, Metadata API, and 1 more. Tagged areas include Disasters, Emergencies, Federal Government, Flood Insurance, and Hazard Mitigation.


  The Federal Emergency Management Agency catalog on APIs.io includes 1 Spectral governance ruleset.


  Federal Emergency Management Agency''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Federal Emergency Management Agency Plans Pricing
  plan_count: 3
  slug: federal-emergency-management-agency-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Federal Emergency Management Agency Rate Limits
  slug: federal-emergency-management-agency-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Federal Emergency Management Agency — openfema rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: openfema-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 23.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 47.3
    developer_ergonomics: 11.9
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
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
screenshot: https://apis.io/screenshots/federal-emergency-management-agency/federal-emergency-management-agency-2026-10-11T185033.png
security:
- kind: domain-security
  name: Federal Emergency Management Agency Domain Security
  slug: federal-emergency-management-agency-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: federal-emergency-management-agency
tags:
- Disasters
- Emergencies
- Federal Government
- Flood Insurance
- Hazard Mitigation
website: https://www.fema.gov/
---
