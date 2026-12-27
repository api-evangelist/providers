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
- description: FIX protocol connectivity to Bloomberg Tradebook for electronic order routing, execution reporting, and position updates across equities, futures, options, and FX markets. Supports FIX 4.2, 4.4, and 5
  name: Bloomberg Tradebook FIX API
  slug: tradebook-fix-api
- description: Integration between Bloomberg's Electronic Order Management System (EMSX) and Tradebook for seamless order routing from the Bloomberg Terminal to Tradebook execution desks and algorithms.
  name: Bloomberg EMSX-Tradebook Integration
  slug: emsx-tradebook-integration
- description: Bloomberg Tradebook's foreign exchange marketplace for electronic FX spot, forward, and swap execution. Launched in 2007, providing competitive FX pricing and execution from major liquidity providers.
  name: Bloomberg Tradebook FX Marketplace
  slug: tradebook-fx
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-tradebook/well-known/bloomberg-tradebook-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-tradebook-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-tradebook/well-known/bloomberg-tradebook-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-tradebook-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-tradebook/well-known/bloomberg-tradebook-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-tradebook-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tradebook/hosts/bloomberg-tradebook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-tradebook-hosts.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-tradebook/integrations/bloomberg-tradebook-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bloomberg-tradebook-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-tradebook/vendors/bloomberg-tradebook-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-tradebook-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-tradebook/security/bloomberg-tradebook-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-tradebook-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tradebook/plans/bloomberg-tradebook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-tradebook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-tradebook/rate-limits/bloomberg-tradebook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-tradebook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-tradebook/finops/bloomberg-tradebook-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-tradebook-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-tradebook/security/bloomberg-tradebook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-tradebook-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bloomberg.com/professional/product/tradebook/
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
description: Bloomberg Tradebook is an electronic brokerage and agency trading platform offering execution services across global equities, futures, options, and foreign exchange. Founded in 1996 as a Bloomberg LP subsidiary, Tradebook provides algorithmic trading, direct market access, and transaction cost analysis (TCA) via FIX protocol connectivity and integration with Bloomberg Terminal workflows.
features:
- description: Access to Tradebook's proprietary and third-party trading algorithms.
  name: Algorithmic Trading
- description: DMA connectivity to global equity and futures exchanges.
  name: Direct Market Access
- description: TCA reporting for evaluating execution quality and broker performance.
  name: Transaction Cost Analysis
- description: Standard FIX protocol integration for order routing and execution.
  name: FIX Connectivity
- description: Electronic FX marketplace for competitive spot and forward execution.
  name: FX Execution
- description: Access to global equity, futures, options, and FX markets through one platform.
  name: Global Execution
finops:
- has_sources: false
  method: generated
  name: Bloomberg Tradebook Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-tradebook-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-tradebook.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Tradebook
nav: Providers
network: true
overview: 'Bloomberg Tradebook is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Tradebook, Electronic Trading, Stocks, Futures, and Options.


  Bloomberg Tradebook''s developer surface includes developer portal, documentation, support, and 16 more developer resources.'
plans:
- name: Bloomberg Tradebook Plans Pricing
  plan_count: 3
  slug: bloomberg-tradebook-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Bloomberg Tradebook Rate Limits
  slug: bloomberg-tradebook-rate-limits
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 20.6
      score: 31.2
      weight: 0.15
    base: 18.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 20.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-tradebook/bloomberg-tradebook-2026-07-25T203405.png
security:
- kind: domain-security
  name: Bloomberg Tradebook Domain Security
  slug: bloomberg-tradebook-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Tradebook Vulnerability Disclosure
  slug: bloomberg-tradebook-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-tradebook
tags:
- Tradebook
- Electronic Trading
- Stocks
- Futures
- Options
- Foreign Exchange
- Agency Brokerage
- Bloomberg
use_cases:
- description: Execute equity orders globally with algorithmic and DMA strategies.
  name: Equity Execution
- description: Trade global futures contracts through Tradebook's electronic platform.
  name: Futures Trading
- description: Execute FX transactions competitively through Tradebook's FX marketplace.
  name: FX Execution
- description: Analyze execution quality and broker performance with TCA reporting.
  name: Execution Quality Measurement
website: https://bloomberg.com
---
