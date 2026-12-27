---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: USAspending.gov Agentic Access
  operation_count: 14
  slug: usaspending-agentic-access
  summary_line: 14 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Per-agency profile, budget, and award data.
  name: USAspending.gov Agency API
  slug: usaspending-agency-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  description: Advanced search and filtering across award and subaward spending.
  name: USAspending.gov Awards Search API
  slug: usaspending-awards-search-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Federal budget functional classification reference data.
  name: USAspending.gov Budget Functions API
  slug: usaspending-budget-functions-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  description: Asynchronous bulk CSV/TSV/text export of filtered spending data.
  name: USAspending.gov Bulk Download API
  slug: usaspending-bulk-download-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  description: Disaster and emergency (including COVID-19) supplemental funding data.
  name: USAspending.gov Disaster API
  slug: usaspending-disaster-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  description: Federal account and Treasury Account Symbol (TAS) data.
  name: USAspending.gov Federal Accounts API
  slug: usaspending-federal-accounts-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  description: Recipient (awardee) profile and search data.
  name: USAspending.gov Recipient API
  slug: usaspending-recipient-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Reference and typeahead/autocomplete lookup data.
  name: USAspending.gov References API
  slug: usaspending-references-api
- baseURL: https://api.usaspending.gov/api/v2
  baseurl_source: declared
  description: Subaward (pass-through award) listings scoped to a prime award.
  name: USAspending.gov Subawards API
  slug: usaspending-subawards-api
- description: US federal spending data
  name: USAspending.gov
  slug: usaspendinggov
artifact_total: 24
collections:
- collection_type: open
  name: USAspending Agency API
  slug: open-usaspending-agency-api
- collection_type: open
  name: USAspending Agency Awards Search API
  slug: open-usaspending-awards-search-api
- collection_type: open
  name: USAspending Agency Budget Functions API
  slug: open-usaspending-budget-functions-api
- collection_type: open
  name: USAspending Agency Bulk Download API
  slug: open-usaspending-bulk-download-api
- collection_type: open
  name: USAspending Agency Disaster API
  slug: open-usaspending-disaster-api
- collection_type: open
  name: USAspending Agency Federal Accounts API
  slug: open-usaspending-federal-accounts-api
- collection_type: open
  name: USAspending Agency Recipient API
  slug: open-usaspending-recipient-api
- collection_type: open
  name: USAspending Agency References API
  slug: open-usaspending-references-api
- collection_type: open
  name: USAspending Agency Subawards API
  slug: open-usaspending-subawards-api
- collection_type: open
  name: USAspending API
  slug: open-usaspending
common:
- group: company
  title: ''
  type: Blog
  url: https://www.usaspending.gov/blog/
- group: other
  href: https://artifacts.apis.io/usaspending/capabilities/usaspending-capability-edges.yml
  title: USAspending.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/usaspending-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/usaspending/agentic-access/usaspending-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usaspending-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/usaspending/security/usaspending-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usaspending-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fedspendingtransparency
- group: company
  title: ''
  type: Website
  url: https://www.usaspending.gov
- group: docs
  title: ''
  type: Documentation
  url: https://api.usaspending.gov/docs/endpoints
- group: operate
  href: https://artifacts.apis.io/usaspending/rate-limits/usaspending-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/usaspending-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://api.usaspending.gov/
created: '2026-07-03'
description: USAspending.gov is the official open data source of federal spending information operated by the U.S. Department of the Treasury's Bureau of the Fiscal Service, implementing the DATA Act's transparency mandate. The underlying USAspending API (api.usaspending.gov) is a free, public, unauthenticated REST API that exposes federal contracts, grants, loans, direct payments, and other financial assistance awards, along with agency budgets, federal account and Treasury Account Symbol data, recipient profiles, and COVID-19 / disaster emergency relief spending. Most search and listing endpoints accept a POST with a JSON filter object rather than query parameters, given the complexity of the filter combinations; simpler lookup endpoints use GET with path parameters. The API and the usaspending-api server are open source.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/usaspending.png
layout: provider
modified: '2026-10-06'
name: USAspending.gov
nav: Providers
network: true
overview: 'USAspending.gov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Agency API, Awards Search API, Budget Functions API, and 7 more. Tagged areas include Government, Federal Spending, Open Data, Contracts, and Grants.


  The USAspending.gov catalog on APIs.io includes 1 Spectral governance ruleset.


  USAspending.gov''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 3
  name: USAspending.gov Rate Limits
  slug: usaspending-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: USAspending.gov API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: usaspending-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.3
      score: 4.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.79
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
    contract_quality: 49.4
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 23.8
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
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/usaspending/usaspending-2026-09-02T165227.png
security:
- kind: domain-security
  name: USAspending.gov Domain Security
  slug: usaspending-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: usaspending
tags:
- Government
- Federal Spending
- Open Data
- Contracts
- Grants
- DATA Act
- Transparency
- Public Sector
- Government Data
website: https://www.usaspending.gov
---
