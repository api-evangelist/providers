---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Intercontinental Exchange Agentic Access
  operation_count: 4
  slug: intercontinental-exchange-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.theice.com
  baseurl_source: declared
  description: The ICE Consolidated Feed API provides developers with access to ICE Data Services real-time and delayed market data. The API delivers consolidated market data feeds from exchanges operated by Interco
  name: ICE Consolidated Feed API
  slug: consolidated-feed-api
- description: The ICE Data Services API provides access to market data, reference data, and analytics from Intercontinental Exchange. The IDS Portal provides documentation, tools, and software required for integrat
  name: ICE Data Services API
  slug: data-services-api
- description: The ICE Mortgage Technology Developer Portal is a self-service solution providing developers with resources and documentation to build and deploy mortgage lending applications. It includes a comprehen
  name: ICE Mortgage Technology Developer Portal
  slug: mortgage-technology-api
artifact_total: 17
collections:
- collection_type: open
  name: ICE Consolidated Feed API
  slug: open-ice-consolidated-feed-api
- collection_type: open
  name: ICE Consolidated Feed Instruments API
  slug: open-intercontinental-exchange-instruments-api
- collection_type: open
  name: ICE Consolidated Feed Instruments Market Data API
  slug: open-intercontinental-exchange-market-data-api
- collection_type: open
  name: ICE Consolidated Feed Instruments Reference Data API
  slug: open-intercontinental-exchange-reference-data-api
common:
- group: other
  href: https://artifacts.apis.io/intercontinental-exchange/capabilities/intercontinental-exchange-capability-edges.yml
  title: Intercontinental Exchange Business Capability Map
  type: CapabilityMap
  url: capabilities/intercontinental-exchange-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/intercontinental-exchange/plans/intercontinental-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intercontinental-exchange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intercontinental-exchange/rate-limits/intercontinental-exchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intercontinental-exchange-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intercontinental-exchange/finops/intercontinental-exchange-finops.yml
  title: ''
  type: FinOps
  url: finops/intercontinental-exchange-finops.yml
- group: agent
  href: https://artifacts.apis.io/intercontinental-exchange/agentic-access/intercontinental-exchange-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intercontinental-exchange-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/intercontinental-exchange/security/intercontinental-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intercontinental-exchange-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/intercontinental-exchange/authentication/intercontinental-exchange-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intercontinental-exchange-authentication.yml
- group: build
  href: https://artifacts.apis.io/intercontinental-exchange/packages/intercontinental-exchange-packages.yml
  title: ''
  type: Packages
  url: packages/intercontinental-exchange-packages.yml
- group: build
  href: https://artifacts.apis.io/intercontinental-exchange/packages/intercontinental-exchange-packages.yml
  title: ''
  type: SDKs
  url: packages/intercontinental-exchange-packages.yml
- group: agent
  href: https://artifacts.apis.io/intercontinental-exchange/well-known/intercontinental-exchange-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intercontinental-exchange-well-known.yml
- group: agent
  href: https://artifacts.apis.io/intercontinental-exchange/llms/intercontinental-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intercontinental-exchange-llms.txt
- group: design
  href: https://artifacts.apis.io/intercontinental-exchange/conformance/intercontinental-exchange-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intercontinental-exchange-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ice.com/privacy-security-center/security
- group: auth
  href: https://artifacts.apis.io/intercontinental-exchange/security/intercontinental-exchange-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/intercontinental-exchange-trust-center.yml
- group: design
  href: https://artifacts.apis.io/intercontinental-exchange/lifecycle/intercontinental-exchange-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/intercontinental-exchange-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.ice.com/status
- group: design
  href: https://artifacts.apis.io/intercontinental-exchange/conventions/intercontinental-exchange-conventions.yml
  title: ''
  type: Conventions
  url: conventions/intercontinental-exchange-conventions.yml
- group: design
  href: https://artifacts.apis.io/intercontinental-exchange/components/intercontinental-exchange-components.yml
  title: ''
  type: Components
  url: components/intercontinental-exchange-components.yml
- group: design
  href: https://artifacts.apis.io/intercontinental-exchange/data-model/intercontinental-exchange-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intercontinental-exchange-data-model.yml
- group: agent
  href: https://artifacts.apis.io/intercontinental-exchange/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/intercontinentalexchange
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ice.com/privacy-security-center/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ice.com/privacy-security-center
- group: company
  title: ''
  type: Blog
  url: https://www.ice.com/insights
- group: operate
  title: ''
  type: Support
  url: https://developer.theice.com/hc/en-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/icemarkets
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.theice.com/hc/en-us
- group: start
  title: ''
  type: Portal
  url: https://developer.theice.com/hc/en-us
- group: company
  title: ''
  type: Website
  url: https://www.ice.com/
- group: commercial
  href: https://artifacts.apis.io/intercontinental-exchange/terms/intercontinental-exchange-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/intercontinental-exchange-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/intercontinental-exchange/privacy/intercontinental-exchange-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intercontinental-exchange-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/intercontinental-exchange/compliance/intercontinental-exchange-compliance.yml
  title: ''
  type: Attestations
  url: compliance/intercontinental-exchange-compliance.yml
- group: other
  href: https://artifacts.apis.io/intercontinental-exchange/eligibility/intercontinental-exchange-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/intercontinental-exchange-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/intercontinental-exchange/ai-preferences/intercontinental-exchange-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/intercontinental-exchange-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/intercontinental-exchange/data-license/intercontinental-exchange-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/intercontinental-exchange-data-license.yml
created: '2026-03-21'
description: Intercontinental Exchange (ICE) operates global exchanges, clearing houses, and data services for financial and commodity markets, including the New York Stock Exchange (NYSE). ICE provides multiple developer portals including the Developer Center at developer.theice.com for market data APIs, the IDS Portal for real-time data integration, and the ICE Mortgage Technology Developer Portal for lending application development.
finops:
- has_sources: true
  method: generated
  name: Intercontinental Exchange Finops
  primary_unit: ''
  service_category: Market Data
  slug: intercontinental-exchange-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intercontinental-exchange.png
layout: provider
modified: '2026-07-22'
name: Intercontinental Exchange
nav: Providers
network: true
overview: 'Intercontinental Exchange publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including ICE Consolidated Feed API, and 2 more. Tagged areas include Commodities, Financial Exchanges, Market Data, NYSE, and Trading.


  The Intercontinental Exchange catalog on APIs.io includes 1 Spectral governance ruleset.


  Intercontinental Exchange''s developer surface includes authentication, engineering blog, support, developer portal, and 31 more developer resources.'
plans:
- name: Intercontinental Exchange Plans Pricing
  plan_count: 1
  slug: intercontinental-exchange-plans-pricing
press:
- date: ''
  title: 'Intercontinental Exchange''s AI Strategy: Analysis of ...'
  url: https://www.klover.ai/intercontinental-exchange-ai-strategy-analysis-of-dominance-in-global-financial-exchanges-clearinghouses/
- date: ''
  title: How Intercontinental Exchange is Taking AI from ...
  url: https://www.nvidia.com/en-us/on-demand/session/gtc25-s72463/
- date: ''
  title: Insights on AI and Data Management from Intercontinental ...
  url: https://www.linkedin.com/posts/allysonklein_insights-on-ai-and-data-management-from-intercontinental-activity-7328551226986377217-DQnR
- date: ''
  title: ICE Collaborates with Space Intelligence to Launch ICE's ...
  url: https://ir.theice.com/press/news-details/2024/ICE-Collaborates-with-Space-Intelligence-to-Launch-ICEs-Commodity-Traceability-Service/default.aspx
- date: ''
  title: National Housing Conference and ICE host industry ...
  url: https://nhc.org/press-release/national-housing-conference-and-ice-host-industry-leaders-and-experts-to-explore-technologys-transformative-impact-on-housing-finance/
random_paper: 9
rate_limits:
- limit_count: 1
  name: Intercontinental Exchange Rate Limits
  slug: intercontinental-exchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Intercontinental Exchange API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: intercontinental-exchange-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.33
      facet: regulatory
      mean: 20.6
      score: 29.5
      weight: 0.15
    base: 44.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.96
  coverage:
    artifact_dirs: 39
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 47.1
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/intercontinental-exchange/intercontinental-exchange-2026-06-20T183442.png
security:
- kind: authentication
  name: Intercontinental Exchange Authentication
  slug: intercontinental-exchange-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Intercontinental Exchange Domain Security
  slug: intercontinental-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Intercontinental Exchange Trust Center
  slug: intercontinental-exchange-trust-center
  summary_line: SOC 1, SOC 2
skill_count: 2
skills:
- name: Pull historical market data
  slug: intercontinental-exchange-pull-market-history
  url: https://artifacts.apis.io/intercontinental-exchange/skills/intercontinental-exchange-pull-market-history.md
- name: Quote an ICE instrument
  slug: intercontinental-exchange-quote-an-instrument
  url: https://artifacts.apis.io/intercontinental-exchange/skills/intercontinental-exchange-quote-an-instrument.md
slug: intercontinental-exchange
tags:
- Commodities
- Financial Exchanges
- Market Data
- NYSE
- Trading
- Fortune 1000
website: https://www.ice.com/
---
