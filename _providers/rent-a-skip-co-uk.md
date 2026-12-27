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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Rent A Skip Agentic Access
  operation_count: 2
  slug: rent-a-skip-co-uk-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://www.rent-a-skip.co.uk
  baseurl_source: declared
  description: Council skip permit rules.
  name: Rent A Skip Permits API
  slug: rent-a-skip-co-uk-permits-api
- baseURL: https://www.rent-a-skip.co.uk
  baseurl_source: declared
  description: Indicative skip hire price ranges.
  name: Rent A Skip Prices API
  slug: rent-a-skip-co-uk-prices-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/rent-a-skip-co-uk/data-model/rent-a-skip-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rent-a-skip-co-uk-data-model.yml
- group: agent
  href: https://artifacts.apis.io/rent-a-skip-co-uk/agentic-access/rent-a-skip-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rent-a-skip-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rent-a-skip-co-uk/rules/rent-a-skip-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/rent-a-skip-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/rent-a-skip-co-uk/vocabulary/rent-a-skip-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rent-a-skip-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rent-a-skip-co-uk/errors/rent-a-skip-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rent-a-skip-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rent-a-skip-co-uk/conformance/rent-a-skip-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rent-a-skip-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rent-a-skip-co-uk/llms/rent-a-skip-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rent-a-skip-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/rent-a-skip-co-uk/well-known/rent-a-skip-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rent-a-skip-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/rent-a-skip-co-uk/hosts/rent-a-skip-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rent-a-skip-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/rent-a-skip-co-uk/vendors/rent-a-skip-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rent-a-skip-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rent-a-skip-co-uk/security/rent-a-skip-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rent-a-skip-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rent-a-skip.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rent-a-skip.co.uk/developers
- group: company
  title: ''
  type: Blog
  url: https://www.rent-a-skip.co.uk/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rent-a-skip.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rent-a-skip.co.uk/privacy
created: '2026-11-23'
description: Rent A Skip provides local skip hire services across the United Kingdom, offering a range of skip sizes from 2 to 12 yards for residential projects and larger RoRo skips for construction sites. Customers receive same‑day or next‑day delivery, clear pricing by postcode, and full waste recycling, with permits arranged on their behalf. The service emphasizes sustainability, quick quotes, and nationwide depot coverage.
image: https://www.rent-a-skip.co.uk/opengraph-image?47f3e86a2ac88b69
json_schemas:
- name: PermitsResponse
  property_count: 0
  slug: rent-a-skip-co-uk-permits-response
- name: PricesResponse
  property_count: 0
  slug: rent-a-skip-co-uk-prices-response
layout: provider
modified: '2026-11-23'
name: Rent A Skip
nav: Providers
network: true
overview: 'Rent A Skip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Permits API and Prices API. Tagged areas include Skip, Waste Management, United Kingdom, Construction, and Rentals.


  The Rent A Skip catalog on APIs.io includes 1 Spectral governance ruleset.


  Rent A Skip''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Rent A Skip API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: rent-a-skip-co-uk-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 34.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 60.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Rent A Skip Domain Security
  slug: rent-a-skip-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rent-a-skip-co-uk
tags:
- Skip
- Waste Management
- United Kingdom
- Construction
- Rentals
website: https://www.rent-a-skip.co.uk/
---
