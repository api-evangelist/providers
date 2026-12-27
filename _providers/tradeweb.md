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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.2
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Electronic trading API for executing trades across fixed income, derivatives, and ETF markets. Supports RFQ (Request for Quote), click-to-trade, and automated execution via AiEX (Automated Intelligent
  name: Tradeweb Trading API
  slug: trading-api
- description: Python API enabling seamless integration between trading strategies and Tradeweb execution. Allows direct connection between Python-coded trading models and Tradeweb for solicited workflows and Automa
  name: Tradeweb Python API
  slug: python-api
- description: FIX protocol connectivity for electronic trading integration with order management systems, risk systems, and third-party trading platforms. Industry-standard FIX messaging for trade execution and str
  name: Tradeweb FIX API
  slug: fix-api
- description: Real-time and historical market data API providing independent pricing information and benchmark OTC pricing data across more than 20 asset classes including government bonds, credit, swaps, and ETFs.
  name: Tradeweb Market Data API
  slug: market-data-api
- description: Approved Publication Arrangement (APA) API enabling market participants to meet MiFID II post-trade transparency requirements. Supports real-time trade reporting across all mandated instrument classes
  name: Tradeweb APA Trade Reporting API
  slug: apa-api
artifact_total: 38
common:
- group: commercial
  href: https://artifacts.apis.io/tradeweb/plans/tradeweb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradeweb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tradeweb/rate-limits/tradeweb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tradeweb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tradeweb/finops/tradeweb-finops.yml
  title: ''
  type: FinOps
  url: finops/tradeweb-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.tradeweb.com/
- group: auth
  href: https://artifacts.apis.io/tradeweb/security/tradeweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradeweb-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tradeweb
- group: start
  title: ''
  type: Portal
  url: https://www.tradeweb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tradeweb.com/our-markets/institutional/integration/
- group: operate
  title: ''
  type: Support
  url: https://www.tradeweb.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.tradeweb.com/newsroom/media-center/insights/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tradeweb.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tradeweb.com/privacy-policy/
- group: design
  href: https://artifacts.apis.io/tradeweb/rules/tradeweb-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/tradeweb-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tradeweb/vocabulary/tradeweb-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/tradeweb-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/tradeweb/json-ld/tradeweb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tradeweb-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tradeweb/json-schema/tradeweb-trade-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tradeweb-trade-schema.json
- group: docs
  href: https://artifacts.apis.io/tradeweb/json-schema/tradeweb-rfq-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tradeweb-rfq-schema.json
- group: commercial
  href: https://artifacts.apis.io/tradeweb/terms/tradeweb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradeweb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradeweb/privacy/tradeweb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradeweb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradeweb/eligibility/tradeweb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradeweb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tradeweb/ai-preferences/tradeweb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tradeweb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tradeweb/data-license/tradeweb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradeweb-data-license.yml
created: '2026-03-16'
description: Tradeweb Markets is a leading global operator of electronic marketplaces for rates, credit, equities, and money markets. The platform provides APIs for electronic trading execution, straight-through processing, market data, trade reporting, and integration with order management and risk systems across more than 40 fixed income and derivatives products.
examples:
- key_count: 13
  name: Tradeweb Rfq Example
  slug: tradeweb-rfq-example
features:
- description: Send RFQs to multiple dealers simultaneously for competitive pricing on fixed income and derivatives.
  name: Request for Quote (RFQ)
- description: Automated trade execution with pre-defined rules for straight-through processing.
  name: Automated Intelligent Execution (AiEX)
- description: One-click trade execution on streaming dealer prices.
  name: Click-to-Trade
- description: Real-time and historical pricing data across 20+ asset classes as an independent benchmark source.
  name: Market Data
- description: MiFID II compliant post-trade transparency reporting via Approved Publication Arrangement.
  name: Trade Reporting (APA)
- description: Automated post-trade processing from execution to settlement with STP vendor integration.
  name: Straight-Through Processing
- description: Direct connection between Python trading models and Tradeweb execution.
  name: Python API
- description: Industry-standard FIX protocol integration with OMS, EMS, and risk systems.
  name: FIX Connectivity
- description: Trading across rates, credit, equities, ETFs, and money markets on a single platform.
  name: Multi-Asset Coverage
- description: Transaction cost analysis and liquidity analytics before trade execution.
  name: Pre-Trade Analytics
finops:
- has_sources: false
  method: generated
  name: Tradeweb Finops
  primary_unit: request
  service_category: API
  slug: tradeweb-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tradeweb.png
json_schemas:
- name: Tradeweb RFQ
  property_count: 11
  slug: tradeweb-rfq
- name: Tradeweb Trade
  property_count: 16
  slug: tradeweb-trade
json_structures:
- name: Tradeweb Trade Structure
  property_count: 0
  slug: tradeweb-trade-structure
jsonld:
- class_count: 29
  name: Tradeweb Context
  property_count: 0
  slug: tradeweb-context
layout: provider
modified: '2026-05-03'
name: Tradeweb
nav: Providers
network: true
overview: 'Tradeweb is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Electronic Trading, Financial Markets, Fixed Income, Market Data, and OTC Trading.


  The Tradeweb catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tradeweb''s developer surface includes developer portal, documentation, support, engineering blog, and 18 more developer resources.'
plans:
- name: Tradeweb Plans Pricing
  plan_count: 3
  slug: tradeweb-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Tradeweb Rate Limits
  slug: tradeweb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tradeweb — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tradeweb-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 17
  extends: []
  name: Tradeweb API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 2
  slug: tradeweb-spectral-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 20.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tradeweb/tradeweb-2026-10-11T193044.png
security:
- kind: domain-security
  name: Tradeweb Domain Security
  slug: tradeweb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tradeweb
solutions:
- description: Electronic marketplace for buy-side institutional trading across fixed income and derivatives.
  name: Tradeweb Institutional
- description: Inter-dealer marketplace for wholesale fixed income and derivatives trading.
  name: Tradeweb Wholesale (Dealerweb)
- description: Electronic marketplace for retail-sized fixed income trading.
  name: Tradeweb Retail
- description: Market data, pricing, and analytics services including APA trade reporting.
  name: Tradeweb Data & Analytics
tags:
- Electronic Trading
- Financial Markets
- Fixed Income
- Market Data
- OTC Trading
use_cases:
- description: Execute government bond, corporate bond, and municipal bond trades electronically.
  name: Institutional Fixed Income Trading
- description: Trade interest rate swaps, credit default swaps, and other OTC derivatives.
  name: Derivatives Execution
- description: Access institutional ETF liquidity with RFQ and portfolio trading workflows.
  name: ETF Trading
- description: Connect Python-based algo strategies directly to Tradeweb execution via API.
  name: Algorithmic Trading
- description: Integrate Tradeweb execution with order management and portfolio management systems.
  name: OMS Integration
- description: Meet MiFID II post-trade transparency requirements via APA trade reporting.
  name: Regulatory Reporting
- description: Access independent OTC pricing data for valuation, risk, and compliance.
  name: Market Data Analytics
- description: Execute US Treasury and government bond trades across CLOB and RFQ protocols.
  name: Treasury Management
website: https://www.tradeweb.com/
---
