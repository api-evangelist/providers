---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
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
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Ameren Illinois Share My Usage API implements the Green Button Connect My Data program, providing authorized third parties access to up to 24 months of historical electric energy usage data for re
  name: Ameren Share My Usage API
  slug: share-my-usage-api
- description: 'The Ameren Renewables Portal enables generation owners to manage community solar and collectively owned generation facilities, track subscriber accounts, and manage billing usage credits in Illinois. '
  name: Ameren Renewables Portal API
  slug: renewables-portal-api
artifact_total: 21
common:
- group: auth
  href: https://artifacts.apis.io/ameren/security/ameren-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ameren-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ameren/security/ameren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ameren-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmerenCorp
- group: agent
  href: https://artifacts.apis.io/ameren/well-known/ameren-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ameren-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ameren/well-known/ameren-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ameren-security.txt
- group: auth
  href: https://artifacts.apis.io/ameren/security/ameren-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ameren-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ameren/authentication/ameren-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ameren-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ameren/scopes/ameren-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ameren-scopes.yml
- group: design
  href: https://artifacts.apis.io/ameren/conformance/ameren-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ameren-conformance.yml
- group: design
  href: https://artifacts.apis.io/ameren/conventions/ameren-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ameren-conventions.yml
- group: design
  href: https://artifacts.apis.io/ameren/lifecycle/ameren-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ameren-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ameren/packages/ameren-packages.yml
  title: ''
  type: Packages
  url: packages/ameren-packages.yml
- group: agent
  href: https://artifacts.apis.io/ameren/llms/ameren-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ameren-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ameren/plans/ameren-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ameren-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ameren/rate-limits/ameren-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ameren-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ameren/finops/ameren-finops.yml
  title: ''
  type: FinOps
  url: finops/ameren-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.ameren.com/partners/account-and-data/share-my-usage
- group: operate
  title: ''
  type: Support
  url: https://www.ameren.com/customer-service
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ameren.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ameren.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://gp.ameren.com/third-party-registration/instructions
- group: start
  title: ''
  type: Login
  url: https://login.eiam.ece.ameren.com/am/XUI/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ameren
- group: company
  title: ''
  type: Website
  url: https://www.ameren.com/
- group: start
  title: ''
  type: Portal
  url: https://www.ameren.com/partners/account-and-data/share-my-usage
- group: commercial
  href: https://artifacts.apis.io/ameren/terms/ameren-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ameren-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ameren/privacy/ameren-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ameren-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ameren/eligibility/ameren-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ameren-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ameren/ai-preferences/ameren-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ameren-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ameren/data-license/ameren-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ameren-data-license.yml
created: '2026-03-23'
description: Ameren Corporation is a regulated electric and natural gas utility serving customers in Missouri and Illinois. The company provides reliable energy delivery, smart grid infrastructure, and renewable energy programs. Ameren Illinois implements the Green Button Connect My Data program (Share My Usage) based on the ESPI standard, enabling authorized third parties to access customer energy usage data. Ameren also operates a Renewables Portal for community solar generation owners and participates in grid modernization initiatives.
features:
- description: Standard-based program (ESPI/NAESB) enabling authorized third parties to access customer electric energy usage data with OAuth customer authorization for energy analysis, billing, and research.
  name: Green Button Connect My Data
- description: Advanced smart meter deployment enabling two-way communication, real-time usage monitoring, and automated data collection for Illinois and Missouri service territories.
  name: Smart Meter Infrastructure
- description: Online portal for community solar and generation owners to manage subscriber accounts and billing usage credits in Illinois.
  name: Community Solar Renewables Portal
- description: Advanced outage detection, automated notification, and faster power restoration capabilities through smart grid infrastructure.
  name: Outage Management and Restoration
- description: Rebates and incentive programs for residential and business customers to reduce energy consumption and improve efficiency.
  name: Energy Efficiency Programs
finops:
- has_sources: true
  method: generated
  name: Ameren Finops
  primary_unit: ''
  service_category: Utility / Energy
  slug: ameren-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ameren.png
integrations:
- description: Ameren Illinois participates in the national Green Button initiative providing standardized energy data access across utilities.
  name: Green Button Alliance
- description: Aclara serves as Ameren Illinois's authorized data custodian for the Share My Usage Green Button program.
  name: Aclara
- description: Energy Services Provider Interface standard from NAESB for energy usage data exchange in XML format via authenticated API.
  name: ESPI Standard
layout: provider
modified: '2026-09-02'
name: Ameren
nav: Providers
network: true
overview: 'Ameren is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Utility, Energy, Electric, Natural Gas, and Smart Grid.


  Ameren''s developer surface includes authentication, documentation, support, signup flow, developer portal, and 25 more developer resources.'
plans:
- name: Ameren Plans Pricing
  plan_count: 0
  slug: ameren-plans-pricing
press:
- date: ''
  title: St. Louis Public Radio
  url: https://www.facebook.com/stlpublicradio/posts/multiple-large-data-centers-have-signed-binding-electric-agreements-with-ameren-/1480897600709260/
- date: ''
  title: Avista, PG&E, Ameren AI demonstrations show great ...
  url: https://www.utilitydive.com/news/avista-pge-ameren-ai-utilities-modeling/740705/
- date: ''
  title: Document
  url: https://www.sec.gov/Archives/edgar/data/1002910/000100291026000013/q12026ex991earningsrelease.htm
- date: ''
  title: Ameren Announces 2025 Results, Affirms Guidance for ...
  url: https://www.prnewswire.com/news-releases/ameren-announces-2025-results-affirms-guidance-for-2026-earnings-and-issues-long-term-growth-guidance-302685673.html
- date: ''
  title: Ameren Announces 2025 Results, Affirms Guidance for 2026 ...
  url: https://www.amereninvestors.com/investors/financial-releases/financial-releases-details/2026/Ameren-Announces-2025-Results-Affirms-Guidance-for-2026-Earnings-and-Issues-Long-Term-Growth-Guidance/default.aspx
random_paper: 32
rate_limits:
- limit_count: 0
  name: Ameren Rate Limits
  slug: ameren-rate-limits
scopes:
- name: Ameren Scopes
  scope_count: 9
  slug: ameren-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.39
      facet: regulatory
      mean: 13.2
      score: 35.8
      weight: 0.15
    base: 23.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 27.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ameren/ameren-2026-08-07T174227.png
security:
- kind: authentication
  name: Ameren Authentication
  slug: ameren-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ameren Domain Security
  slug: ameren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ameren Vulnerability Disclosure
  slug: ameren-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ameren
tags:
- Utility
- Energy
- Electric
- Natural Gas
- Smart Grid
- Green Button
- Renewable Energy
- Fortune 500
use_cases:
- description: Authorized third parties access up to 24 months of customer energy usage data for energy efficiency analysis, billing comparisons, and academic research.
  name: Energy Usage Data Analysis
- description: Generation owners manage community solar subscriber accounts and billing credits through the Renewables Portal.
  name: Community Solar Management
- description: Third-party apps and devices integrate with Ameren usage data via Green Button to provide energy management and automation services.
  name: Smart Home Integration
- description: Retail electric suppliers and comparison platforms access usage data to provide customers with competitive supply options.
  name: Retail Electric Supply Comparison
website: https://www.ameren.com/
---
