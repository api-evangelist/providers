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
api_count: 4
apis:
- description: Access Bloomberg ESG scores, environmental KPIs, social metrics, and governance data for thousands of companies globally. Sourced from company disclosures and standardized for comparability across sec
  name: Bloomberg ESG Data API
  slug: esg-data-api
- description: Access comprehensive green, social, sustainability, and sustainability-linked bond data including use of proceeds, project categories, certifications, and post-issuance reporting aligned to ICMA Green
  name: Bloomberg Green Bond API
  slug: green-bond-api
- description: Access physical climate risk scores, transition risk metrics, carbon emissions data, and TCFD-aligned analytics for companies and portfolios. Supports climate stress testing and scenario analysis.
  name: Bloomberg Climate Risk Data API
  slug: climate-risk-api
- description: Access Principal Adverse Indicators (PAIs) and other data points required for EU Sustainable Finance Disclosure Regulation (SFDR) reporting for investment products and portfolios.
  name: Bloomberg SFDR Data API
  slug: sfdr-api
artifact_total: 20
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/well-known/bloomberg-sustainable-finance-products-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-sustainable-finance-products-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/well-known/bloomberg-sustainable-finance-products-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-sustainable-finance-products-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/well-known/bloomberg-sustainable-finance-products-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-sustainable-finance-products-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/hosts/bloomberg-sustainable-finance-products-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-sustainable-finance-products-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/vendors/bloomberg-sustainable-finance-products-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-sustainable-finance-products-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/security/bloomberg-sustainable-finance-products-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-sustainable-finance-products-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/plans/bloomberg-sustainable-finance-products-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-sustainable-finance-products-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/rate-limits/bloomberg-sustainable-finance-products-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-sustainable-finance-products-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/finops/bloomberg-sustainable-finance-products-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-sustainable-finance-products-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/security/bloomberg-sustainable-finance-products-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-sustainable-finance-products-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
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
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/terms/bloomberg-sustainable-finance-products-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-sustainable-finance-products-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/eligibility/bloomberg-sustainable-finance-products-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-sustainable-finance-products-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/ai-preferences/bloomberg-sustainable-finance-products-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-sustainable-finance-products-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-sustainable-finance-products/data-license/bloomberg-sustainable-finance-products-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-sustainable-finance-products-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: developer.bloomberg.com renders only a "Log In" link to /wisp/login (BLPAPI/Data License docs are for Bloomberg customers), api.bloomberg.com/mcp answers 401, and the www.bloomberg.com product pages refuse non-browser clients with 403.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 401
    url: https://api.bloomberg.com/mcp
  - status: 403
    url: https://www.bloomberg.com/professional/solution/esg-data/
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: Bloomberg Sustainable Finance Products provide comprehensive data, analytics, and tools for sustainable investing, green bond markets, ESG integration, and climate risk assessment. Bloomberg serves as a key data provider for sustainable finance markets, offering green bond data, ESG scores, climate analytics, and impact measurement tools aligned with major regulatory frameworks including SFDR, EU Taxonomy, and TCFD.
features:
- description: Standardized ESG disclosure scores for thousands of public companies.
  name: ESG Scores
- description: Use of proceeds, certifications, and reporting data for green and social bonds.
  name: Green Bond Data
- description: Physical and transition climate risk scores and scenario analysis.
  name: Climate Risk Metrics
- description: Principal Adverse Indicators data for EU SFDR regulatory reporting.
  name: SFDR PAI Indicators
- description: Data on company revenue alignment with EU Taxonomy environmental objectives.
  name: EU Taxonomy Alignment
- description: Environmental and social impact metrics for sustainable investments.
  name: Impact Reporting
finops:
- has_sources: false
  method: generated
  name: Bloomberg Sustainable Finance Products Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-sustainable-finance-products-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-sustainable-finance-products.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Sustainable Finance Products
nav: Providers
network: true
overview: 'Bloomberg Sustainable Finance Products is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sustainable Finance, ESG, Green Bonds, Climate Risk, and SFDR.


  Bloomberg Sustainable Finance Products'' developer surface includes developer portal, documentation, support, and 19 more developer resources.'
plans:
- name: Bloomberg Sustainable Finance Products Plans Pricing
  plan_count: 3
  slug: bloomberg-sustainable-finance-products-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Bloomberg Sustainable Finance Products Rate Limits
  slug: bloomberg-sustainable-finance-products-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 20.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.8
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
  previous_composite: 22.8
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
screenshot: https://apis.io/screenshots/bloomberg-sustainable-finance-products/bloomberg-sustainable-finance-products-2026-06-20T173508.png
security:
- kind: domain-security
  name: Bloomberg Sustainable Finance Products Domain Security
  slug: bloomberg-sustainable-finance-products-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Sustainable Finance Products Vulnerability Disclosure
  slug: bloomberg-sustainable-finance-products-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-sustainable-finance-products
tags:
- Sustainable Finance
- ESG
- Green Bonds
- Climate Risk
- SFDR
- EU Taxonomy
- Bloomberg
use_cases:
- description: Integrate ESG data into investment analysis and portfolio construction.
  name: ESG Integration
- description: Satisfy SFDR disclosure requirements for EU-domiciled investment products.
  name: SFDR Reporting
- description: Access market data and reporting frameworks for green bond issuance.
  name: Green Bond Issuance
- description: Disclose TCFD-aligned climate risks in investment portfolios.
  name: Climate Risk Disclosure
- description: Measure and report the environmental and social impact of investments.
  name: Impact Measurement
website: https://bloomberg.com
---
