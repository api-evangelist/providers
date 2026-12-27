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
api_count: 3
apis:
- description: Access BVAL evaluated prices, yield curves, spread data, and pricing transparency metadata for fixed income securities via BLPAPI and Data License. Supports corporate bonds, municipal bonds, governmen
  name: Bloomberg BVAL Pricing API
  slug: bval-api
- description: Evaluated pricing for US municipal bonds with BVAL's deep munis coverage providing independent prices for general obligation, revenue, and specialty municipal securities. Widely used for NAV calculati
  name: Bloomberg BVAL Municipal Bond Pricing
  slug: bval-muni
- description: Evaluated pricing for complex structured finance instruments including ABS, MBS, CMBS, CLOs, and other securitized products using market-consistent models and observable market data inputs.
  name: Bloomberg BVAL Structured Product Pricing
  slug: bval-structured-products
artifact_total: 20
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/well-known/bloomberg-valuation-service-bval-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-valuation-service-bval-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/well-known/bloomberg-valuation-service-bval-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-valuation-service-bval-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/well-known/bloomberg-valuation-service-bval-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-valuation-service-bval-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/hosts/bloomberg-valuation-service-bval-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-valuation-service-bval-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/vendors/bloomberg-valuation-service-bval-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-valuation-service-bval-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/security/bloomberg-valuation-service-bval-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-valuation-service-bval-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/plans/bloomberg-valuation-service-bval-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-valuation-service-bval-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/rate-limits/bloomberg-valuation-service-bval-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-valuation-service-bval-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/finops/bloomberg-valuation-service-bval-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-valuation-service-bval-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/security/bloomberg-valuation-service-bval-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-valuation-service-bval-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/solution/bval/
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
- group: commercial
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/terms/bloomberg-valuation-service-bval-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-valuation-service-bval-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/eligibility/bloomberg-valuation-service-bval-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-valuation-service-bval-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/ai-preferences/bloomberg-valuation-service-bval-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-valuation-service-bval-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-valuation-service-bval/data-license/bloomberg-valuation-service-bval-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-valuation-service-bval-data-license.yml
created: '2024-01-01'
description: Bloomberg Valuation Service (BVAL) is Bloomberg's evaluated pricing service providing independent fair value prices for over 2.5 million fixed income securities including corporate bonds, municipal bonds, government securities, structured products, and derivatives. BVAL prices are designed for portfolio valuation, NAV calculation, regulatory reporting, and risk management, with full transparency on pricing methodology and inputs.
features:
- description: Third-party evaluated prices for over 2.5 million fixed income securities.
  name: Independent Fair Value Prices
- description: Full transparency on pricing methodology, comparable securities, and model inputs.
  name: Price Transparency
- description: Pricing coverage for corporate, government, municipal, and structured products globally.
  name: Coverage Breadth
- description: BVAL prices designed to meet ASC 820/IFRS 13 fair value hierarchy requirements.
  name: Regulatory-Grade Prices
- description: Bloomberg yield curves and spread surfaces used in BVAL pricing.
  name: Yield Curve Data
- description: Full audit trail and pricing justification for regulatory and compliance review.
  name: Audit Trail
finops:
- has_sources: false
  method: generated
  name: Bloomberg Valuation Service (BVAL) Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-valuation-service-bval-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-valuation-service-bval.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Valuation Service (BVAL)
nav: Providers
network: true
overview: 'Bloomberg Valuation Service (BVAL) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include BVAL, Evaluated Pricing, Fixed Income, Fair Value, and Bond Pricing.


  Bloomberg Valuation Service (BVAL)''s developer surface includes developer portal, documentation, support, and 19 more developer resources.'
plans:
- name: Bloomberg Valuation Service (BVAL) Plans Pricing
  plan_count: 3
  slug: bloomberg-valuation-service-bval-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Bloomberg Valuation Service (BVAL) Rate Limits
  slug: bloomberg-valuation-service-bval-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.11
      facet: regulatory
      mean: 13.3
      score: 27.4
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.07
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 23.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-valuation-service-bval/bloomberg-valuation-service-bval-2026-07-25T203407.png
security:
- kind: domain-security
  name: Bloomberg Valuation Service (BVAL) Domain Security
  slug: bloomberg-valuation-service-bval-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Valuation Service (BVAL) Vulnerability Disclosure
  slug: bloomberg-valuation-service-bval-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-valuation-service-bval
tags:
- BVAL
- Evaluated Pricing
- Fixed Income
- Fair Value
- Bond Pricing
- Municipal Bonds
- Structured Products
- Bloomberg
use_cases:
- description: Use BVAL prices for end-of-day NAV calculation for fixed income funds.
  name: NAV Calculation
- description: Value fixed income portfolios at fair value for reporting and analytics.
  name: Portfolio Valuation
- description: Meet fair value measurement requirements for ASC 820 and IFRS 13 reporting.
  name: Regulatory Reporting
- description: Use BVAL prices for mark-to-market and risk analytics.
  name: Risk Management
- description: Value fixed income collateral for repo, lending, and margin purposes.
  name: Collateral Valuation
- description: Calculate accurate returns and attribution using BVAL evaluated prices.
  name: Performance Attribution
website: https://bloomberg.com
---
