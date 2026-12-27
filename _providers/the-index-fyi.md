---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Index Agentic Access
  operation_count: 4
  slug: the-index-fyi-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://theindex.fyi/api
  baseurl_source: declared
  conformant_ops: 2
  description: Approved indie web and small web index sites.
  name: The Index Indexes API
  slug: the-index-fyi-indexes-api
artifact_total: 9
collections:
- collection_type: open
  name: theindex.fyi Indexes API
  slug: open-the-index-fyi-indexes-api
- collection_type: open
  name: theindex.fyi
  slug: open-the-index-fyi
common:
- group: agent
  href: https://artifacts.apis.io/the-index-fyi/agentic-access/the-index-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/the-index-fyi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/the-index-fyi/security/the-index-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-index-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theindex.fyi/
- group: company
  title: ''
  type: AboutUs
  url: https://theindex.fyi/about
- group: docs
  title: ''
  type: Documentation
  url: https://theindex.fyi/api/docs
- group: docs
  href: https://artifacts.apis.io/the-index-fyi/openapi/_original/the-index-fyi-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/the-index-fyi-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/the-index-fyi/plans/the-index-fyi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-index-fyi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-index-fyi/rate-limits/the-index-fyi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-index-fyi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-index-fyi/finops/the-index-fyi-finops.yml
  title: ''
  type: FinOps
  url: finops/the-index-fyi-finops.yml
created: '2026-05-23'
description: theindex.fyi is a maintained meta-index of indie web and small web index sites — a curated catalog of curated catalogs. It tracks ~40 indexes spanning six categories (curated directories, RSS / feed aggregators, search engines, random-discovery tools, constraint-based clubs, and IndieWeb infrastructure), and exposes the catalog through a public, read-only JSON:API.
finops:
- has_sources: false
  method: generated
  name: The Index Finops
  primary_unit: ''
  service_category: API
  slug: the-index-fyi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-index-fyi.png
layout: provider
modified: '2026-05-23'
name: The Index
nav: Providers
network: true
overview: 'The Index publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Indexes API. Tagged areas include Indie Web, Small Web, Directories, Search, and RSS.


  The The Index catalog on APIs.io includes 1 Spectral governance ruleset.


  The Index''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: The Index Plans Pricing
  plan_count: 1
  slug: the-index-fyi-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: The Index Rate Limits
  slug: the-index-fyi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: The Index API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: the-index-fyi-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 26.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 24.3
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/the-index-fyi/the-index-fyi-2026-06-20T195220.png
security:
- kind: domain-security
  name: The Index Domain Security
  slug: the-index-fyi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: the-index-fyi
tags:
- Indie Web
- Small Web
- Directories
- Search
- RSS
- Webrings
- Open Data
- JSON:API
website: https://theindex.fyi/
---
