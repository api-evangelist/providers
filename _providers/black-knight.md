---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 9 published API entries'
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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: documented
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
  score: 4.3
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: MSP (Mortgage Servicing Platform) was Black Knight's flagship product — the mainframe-rooted system of record that services the majority of US first-mortgage loans. MSP DX (Direct Exchange) is the RES
  name: MSP DX (Direct Exchange) APIs
  slug: msp-dx
- description: Borrower-facing servicing capabilities including the Promise To Pay API, which enables clients to document borrower payment promises along with reason codes, supporting collection workflows. Originall
  name: Servicing Digital / Promise To Pay APIs
  slug: servicing-digital
- description: LoanSphere was Black Knight's umbrella brand for default management (foreclosure, bankruptcy, loss-mitigation case management), document services (eClosing, eVault, eRecording via Simplifile/DocVerify
  name: LoanSphere Default, Document & Decisioning Suite
  slug: loansphere
- description: Empower was Black Knight's mid-to-enterprise loan origination system. After the ICE acquisition, Empower coexists with ICE's larger Encompass LOS (from the 2020 Ellie Mae acquisition). Empower API acc
  name: Empower LOS APIs
  slug: empower-los
- description: Although Encompass came to ICE via the 2020 Ellie Mae acquisition (not Black Knight), it is now the canonical LOS API surface under ICE Mortgage Technology and effectively supersedes the Empower publi
  name: Encompass Developer Connect (sibling product under ICE)
  slug: encompass-developer-connect
- description: Optimal Blue's Product & Pricing Engine (PPE) generates eligible products and pricing for any user in any format and automates loan creation, locking, post-lock management, and secondary / lock-desk w
  name: Optimal Blue Product & Pricing APIs (divested to Constellation)
  slug: optimal-blue-ppe
- description: Workflow and data APIs for the Resitrader loan-trading application — execute trades, manage data modules, centralize trading operations. Now operated by Optimal Blue under Constellation Software owner
  name: Optimal Blue Loan Trading APIs (Resitrader)
  slug: optimal-blue-trading
- description: Data tools including 16 Mortgage Market Rate Indices, integrable into dashboards. Successor to Black Knight's Originations Market Monitor and Mortgage Monitor data products at the API level.
  name: Optimal Blue Business Intelligence APIs
  slug: optimal-blue-business-intelligence
- description: Loansifter is the turnkey PPE for mortgage brokers — generate and display eligible products and pricing across borrower scenarios. Originally a Black Knight (via Optimal Blue) product, now under Const
  name: Optimal Blue Broker Pricing APIs (Loansifter)
  slug: optimal-blue-broker-pricing
artifact_total: 43
common:
- group: company
  title: ''
  type: Blog
  url: https://mortgagetech.ice.com/blog
- group: auth
  href: https://artifacts.apis.io/black-knight/security/black-knight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/black-knight-domain-security.yml
- group: company
  title: Successor site (blackknightinc.com redirects here)
  type: Website
  url: https://mortgagetech.ice.com
- group: company
  title: 302-redirects to mortgagetech.ice.com
  type: LegacyWebsite
  url: https://www.blackknightinc.com
- group: other
  title: Intercontinental Exchange (NYSE ICE) — acquired Sept 2023
  type: ParentCompany
  url: https://www.ice.com
- group: start
  title: ICE Developer Portal (Mortgage Servicing, Fixed Income & Data Services)
  type: DeveloperPortal
  url: https://developer.ice.com
- group: start
  title: ICE Mortgage Technology Developer Portal (Encompass Developer Connect)
  type: DeveloperPortal
  url: https://developer.icemortgagetechnology.com
- group: start
  title: Optimal Blue Digital Marketplace (now Constellation Software)
  type: DeveloperPortal
  url: https://digitalmarketplace.optimalblue.com
- group: build
  title: 6 public sample repos (exp19-exp21 series, api-best-practices)
  type: GitHubOrganization
  url: https://github.com/ICEMortgageTechnology
- group: build
  title: 0 public repos (pre-rebrand placeholder)
  type: LegacyGitHubOrganization
  url: https://github.com/elliemae
- group: other
  title: ICE completed acquisition of Black Knight Sept 2023 (~$11.7B; Optimal Blue divested to Constellation Software)
  type: Acquisition
  url: https://www.ice.com
- group: design
  href: https://artifacts.apis.io/black-knight/rules/black-knight-rules.yml
  title: ''
  type: SpectralRules
  url: rules/black-knight-rules.yml
- group: design
  href: https://artifacts.apis.io/black-knight/vocabulary/black-knight-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/black-knight-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/black-knight/json-ld/black-knight-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/black-knight-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/black-knight/plans/black-knight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/black-knight-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/black-knight/rate-limits/black-knight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/black-knight-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/black-knight/finops/black-knight-finops.yml
  title: ''
  type: FinOps
  url: finops/black-knight-finops.yml
created: '2026-05-23'
description: 'Black Knight, Inc. was a Jacksonville-based mortgage technology and data provider whose core franchises were MSP (the dominant US loan-servicing platform), LoanSphere (default, document, and decisioning suites), Empower LOS (mid-market loan origination), and the Optimal Blue secondary marketing / product-and-pricing engine. Intercontinental Exchange (NYSE: ICE) acquired Black Knight in September 2023 for approximately $11.7B (down from the originally-announced $13.1B in May 2022) after divesting Optimal Blue to Constellation Software''s Perseus Operating Group as a condition of FTC clearance. Black Knight''s product lines now sit inside ICE Mortgage Technology alongside Encompass (the ex-Ellie Mae LOS). The blackknightinc.com domain redirects to mortgagetech.ice.com, and developer surfaces have migrated to developer.ice.com (MSP DX APIs, Servicing Vault, Loss Mitigation, Payoffs, Promise To Pay) and developer.icemortgagetechnology.com (Encompass Developer Connect). Optimal
  Blue''s APIs are now hosted at digitalmarketplace.optimalblue.com under independent Constellation Software ownership. This profile documents the API surfaces as they existed under Black Knight and tracks the post-acquisition fate of each product line.'
examples:
- key_count: 15
  name: Msp Loan Example
  slug: msp-loan-example
- key_count: 12
  name: Msp Payment Example
  slug: msp-payment-example
- key_count: 12
  name: Optimal Blue Lock Example
  slug: optimal-blue-lock-example
- key_count: 10
  name: Optimal Blue Pricing Example
  slug: optimal-blue-pricing-example
- key_count: 10
  name: Servicing Promise To Pay Example
  slug: servicing-promise-to-pay-example
features:
- description: Mainframe-rooted system of record that historically serviced the majority of US first mortgages; the largest single concentration in mortgage tech.
  name: MSP Loan Servicing of Record
- description: Modern REST surface over MSP covering loan boarding, escrow, payments, payoffs, default management, loss mitigation, investor reporting, stop-advance, and ownership transfer.
  name: MSP DX REST APIs
- description: Foreclosure, bankruptcy, and loss-mitigation case management; document services (eClosing, eVault, eRecording); decisioning analytics.
  name: LoanSphere Default Suite
- description: Mid-to-enterprise loan origination system with partner-gated integration; now coexists with Encompass under ICE.
  name: Empower LOS
- description: Industry-dominant product-and-pricing engine for rate locks and secondary marketing; divested to Constellation Software in 2023.
  name: Optimal Blue PPE
- description: Whole-loan trading platform; part of Optimal Blue, now Constellation.
  name: Resitrader Loan Trading
- description: Optimal Blue Business Intelligence APIs publish 16 mortgage rate indices derived from real-time PPE flow.
  name: 16 Mortgage Market Rate Indices
finops:
- has_sources: false
  method: generated
  name: Black Knight Finops
  primary_unit: ''
  service_category: ''
  slug: black-knight-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/black-knight.png
integrations:
- description: Sibling product under ICE; primary LOS integration target going forward.
  name: Encompass (Ellie Mae) LOS
- description: Cross-sell into ICE's broader data/markets platform.
  name: ICE Fixed Income & Data Services
- description: Optimal Blue Integration Studio ships done-for-you Salesforce connectors.
  name: Salesforce
json_schemas:
- name: MSP Escrow Item
  property_count: 7
  slug: msp-escrow
- name: MSP Loan
  property_count: 15
  slug: msp-loan
- name: MSP Payment
  property_count: 12
  slug: msp-payment
- name: Optimal Blue Rate Lock
  property_count: 12
  slug: optimal-blue-lock
- name: Optimal Blue Pricing Search Result
  property_count: 10
  slug: optimal-blue-pricing
- name: Promise To Pay
  property_count: 10
  slug: servicing-promise-to-pay
json_structures:
- name: Msp Loan Structure
  property_count: 0
  slug: msp-loan-structure
jsonld:
- class_count: 24
  name: Black Knight Context
  property_count: 10
  slug: black-knight-context
layout: provider
modified: '2026-10-06'
name: Black Knight
nav: Providers
network: true
overview: 'Black Knight is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Encompass Developer Connect (sibling product under ICE), and 8 more. Tagged areas include Mortgage, Loan Servicing, Loan Origination, Secondary Marketing, and Default Management.


  The Black Knight catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Black Knight''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: Black Knight Plans Pricing
  plan_count: 4
  slug: black-knight-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Black Knight Rate Limits
  slug: black-knight-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Black Knight — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: black-knight-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Black Knight API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 4
  slug: black-knight-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    base: 31.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 39.5
    developer_ergonomics: 44.2
    discoverability: 57.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/black-knight/black-knight-2026-06-20T173333.png
security:
- kind: domain-security
  name: Black Knight Domain Security
  slug: black-knight-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: black-knight
tags:
- Mortgage
- Loan Servicing
- Loan Origination
- Secondary Marketing
- Default Management
- Investor Reporting
- Product Pricing Engine
- Real Estate Data
- Fintech
- Acquired Company
- ICE Mortgage Technology
use_cases:
- description: Servicers report loan-level activity to GSE and private investors via MSP DX investor-reporting APIs.
  name: Investor Loan Reporting
- description: Default servicers automate foreclosure, bankruptcy, and loss-mitigation case management via Loss Mitigation and Collections APIs.
  name: Default Workflow Automation
- description: Originators lock rates and price loans through Optimal Blue PPE APIs.
  name: Secondary Marketing Rate Lock
- description: Aggregators trade whole loans through Resitrader APIs.
  name: Whole Loan Trading
- description: Servicers document borrower payment commitments through the Promise To Pay API for collection workflows.
  name: Borrower Promise To Pay
website: https://mortgagetech.ice.com
---
