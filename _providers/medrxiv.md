---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: medRxiv Agentic Access
  operation_count: 5
  slug: medrxiv-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.medrxiv.org
  baseurl_source: declared
  description: Retrieve preprint metadata by date interval or DOI
  name: medRxiv Details API
  slug: medrxiv-details-api
- baseURL: https://api.medrxiv.org
  baseurl_source: declared
  description: Retrieve publication records linking preprints to published articles
  name: medRxiv Publications API
  slug: medrxiv-publications-api
- baseURL: https://api.medrxiv.org
  baseurl_source: declared
  description: Retrieve usage statistics for preprints
  name: medRxiv Usage API
  slug: medrxiv-usage-api
artifact_total: 17
collections:
- collection_type: open
  name: medRxiv REST Details API
  slug: open-medrxiv-details-api
- collection_type: open
  name: medRxiv REST Details Publications API
  slug: open-medrxiv-publications-api
- collection_type: open
  name: medRxiv REST Details Usage API
  slug: open-medrxiv-usage-api
common:
- group: commercial
  href: https://artifacts.apis.io/medrxiv/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/medrxiv/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medrxiv/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  href: https://artifacts.apis.io/medrxiv/capabilities/medrxiv-capability-edges.yml
  title: medRxiv Business Capability Map
  type: CapabilityMap
  url: capabilities/medrxiv-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/medrxiv/agentic-access/medrxiv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/medrxiv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/medrxiv/security/medrxiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medrxiv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medrxiv.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.medrxiv.org/about-medrxiv
- group: company
  title: ''
  type: About
  url: https://www.medrxiv.org/about-medrxiv
- group: company
  title: ''
  type: Blog
  url: https://connect.medrxiv.org/medrxiv_xml.php?subject=all
created: '2026-06-13'
description: Cold Spring Harbor Laboratory preprint server for health sciences providing a REST API for searching and accessing medical and clinical research preprints before peer review. The API enables programmatic access to preprint metadata, publication information, and usage statistics for health science papers posted to medRxiv.
examples:
- key_count: 4
  name: Get Preprint By Doi
  slug: get-preprint-by-doi
- key_count: 4
  name: Get Preprints By Date Range
  slug: get-preprints-by-date-range
- key_count: 4
  name: Get Publication Records
  slug: get-publication-records
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medrxiv.png
json_schemas:
- name: PreprintDetail
  property_count: 14
  slug: preprint-detail
- name: PublicationRecord
  property_count: 12
  slug: publication-record
layout: provider
modified: '2026-06-13'
name: medRxiv
nav: Providers
network: true
overview: 'medRxiv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Details API, Publications API, and Usage API. Tagged areas include Health Sciences, Preprints, Research, Open Access, and Medical Research.


  The medRxiv catalog on APIs.io includes 1 Spectral governance ruleset.


  medRxiv''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 7
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: medRxiv — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: medrxiv-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    base: 27.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.31
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 59.3
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 26.3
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
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/medrxiv/medrxiv-2026-06-20T185122.png
security:
- kind: domain-security
  name: medRxiv Domain Security
  slug: medrxiv-domain-security
  summary_line: TLSv1.3 · HSTS
slug: medrxiv
tags:
- Health Sciences
- Preprints
- Research
- Open Access
- Medical Research
- Clinical Research
- Scientific Publications
- Research Repository
website: https://www.medrxiv.org/
---
