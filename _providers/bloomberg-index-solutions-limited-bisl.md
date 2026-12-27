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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Access Bloomberg index constituent data, returns, analytics, and historical data for the Bloomberg Global Aggregate, US Aggregate, Euro Aggregate, and other benchmark indices via BLPAPI and Data Licen
  name: Bloomberg Index Data API
  slug: index-data-api
- description: License Bloomberg indices for use in ETFs, mutual funds, structured products, and other financial instruments. BISL provides benchmark administration services compliant with EU Benchmark Regulation (B
  name: Bloomberg Index Licensing
  slug: index-licensing
artifact_total: 16
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/well-known/bloomberg-index-solutions-limited-bisl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-index-solutions-limited-bisl-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/well-known/bloomberg-index-solutions-limited-bisl-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-index-solutions-limited-bisl-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/well-known/bloomberg-index-solutions-limited-bisl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-index-solutions-limited-bisl-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/hosts/bloomberg-index-solutions-limited-bisl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-index-solutions-limited-bisl-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/vendors/bloomberg-index-solutions-limited-bisl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-index-solutions-limited-bisl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/security/bloomberg-index-solutions-limited-bisl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-index-solutions-limited-bisl-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/plans/bloomberg-index-solutions-limited-bisl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-index-solutions-limited-bisl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/rate-limits/bloomberg-index-solutions-limited-bisl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-index-solutions-limited-bisl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/finops/bloomberg-index-solutions-limited-bisl-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-index-solutions-limited-bisl-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-index-solutions-limited-bisl/security/bloomberg-index-solutions-limited-bisl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-index-solutions-limited-bisl-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/solution/indices/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
created: '2024-01-01'
description: Bloomberg Index Solutions Limited (BISL) is the entity that administers Bloomberg's fixed income and multi-asset indices, including the Bloomberg Global Aggregate Bond Index and other benchmark indices. BISL provides index data, calculations, and licensing for asset managers and financial institutions using Bloomberg indices as benchmarks or for financial product construction.
features:
- description: Daily constituent data including weights, yields, durations, and analytics.
  name: Index Constituents
- description: Daily, monthly, and historical total and excess returns for Bloomberg indices.
  name: Index Returns
- description: Duration, spread, yield, and risk analytics for fixed income indices.
  name: Index Analytics
- description: EU BMR-compliant benchmark administration and governance.
  name: Benchmark Administration
- description: Custom index design and calculation services for institutional clients.
  name: Custom Index Construction
finops:
- has_sources: false
  method: generated
  name: Bloomberg Index Solutions Limited (BISL) Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-index-solutions-limited-bisl-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-index-solutions-limited-bisl.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Index Solutions Limited (BISL)
nav: Providers
network: true
overview: 'Bloomberg Index Solutions Limited (BISL) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Index, Fixed Income, Benchmarks, Multi-Asset, and Index Administration.


  Bloomberg Index Solutions Limited (BISL)''s developer surface includes developer portal, documentation, support, and 15 more developer resources.'
plans:
- name: Bloomberg Index Solutions Limited (BISL) Plans Pricing
  plan_count: 3
  slug: bloomberg-index-solutions-limited-bisl-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Bloomberg Index Solutions Limited (BISL) Rate Limits
  slug: bloomberg-index-solutions-limited-bisl-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 18.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.15
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 16.7
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-index-solutions-limited-bisl/bloomberg-index-solutions-limited-bisl-2026-07-25T203402.png
security:
- kind: domain-security
  name: Bloomberg Index Solutions Limited (BISL) Domain Security
  slug: bloomberg-index-solutions-limited-bisl-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Index Solutions Limited (BISL) Vulnerability Disclosure
  slug: bloomberg-index-solutions-limited-bisl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-index-solutions-limited-bisl
tags:
- Index
- Fixed Income
- Benchmarks
- Multi-Asset
- Index Administration
- Bloomberg
use_cases:
- description: Compare portfolio performance against Bloomberg benchmark indices.
  name: Benchmark Comparison
- description: Replicate Bloomberg indices for passive investment products.
  name: ETF and Fund Replication
- description: Attribute portfolio risk relative to Bloomberg index benchmarks.
  name: Risk Attribution
- description: Use Bloomberg indices as underlying benchmarks for structured products.
  name: Product Structuring
website: https://bloomberg.com
---
