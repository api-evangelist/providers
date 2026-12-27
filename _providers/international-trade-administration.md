---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: International Trade Administration Agentic Access
  operation_count: 7
  slug: international-trade-administration-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://data.trade.gov
  baseurl_source: declared
  description: Search the consolidated list of parties for which the U.S. Government maintains restrictions on certain exports, reexports, or transfers of items. Combines screening lists from the Departments of Comm
  name: International Trade Administration Consolidated Screening List API
  slug: international-trade-administration-consolidated-screening-list-api
- baseURL: https://data.trade.gov
  baseurl_source: declared
  description: Country-specific reports prepared by U.S. embassies covering the market conditions, opportunities, regulations, and business customs for U.S. exporters.
  name: International Trade Administration Country Commercial Guides API
  slug: international-trade-administration-country-commercial-guides-api
- baseURL: https://data.trade.gov
  baseurl_source: declared
  description: Tariff rates and import requirements for U.S. exports across global markets via the Customs Info Database.
  name: International Trade Administration Customs Tariff API
  slug: international-trade-administration-customs-tariff-api
- baseURL: https://data.trade.gov
  baseurl_source: declared
  description: Country-level customs de minimis values - the threshold below which duty and tax do not apply to imported goods.
  name: International Trade Administration De Minimis API
  slug: international-trade-administration-de-minimis-api
- baseURL: https://data.trade.gov
  baseurl_source: declared
  description: Curated market intelligence articles authored by ITA's network of international trade specialists.
  name: International Trade Administration Market Intelligence API
  slug: international-trade-administration-market-intelligence-api
- baseURL: https://data.trade.gov
  baseurl_source: declared
  description: Aggregated international trade events including trade missions, conferences, webinars, and trade shows from federal partners.
  name: International Trade Administration Trade Events API
  slug: international-trade-administration-trade-events-api
artifact_total: 20
collections:
- collection_type: open
  name: International Trade Administration Data Services Consolidated Screening List API
  slug: open-international-trade-administration-consolidated-screening-list-api
- collection_type: open
  name: International Trade Administration Data Services Consolidated Screening List Country Commercial Guides API
  slug: open-international-trade-administration-country-commercial-guides-api
- collection_type: open
  name: International Trade Administration Data Services Consolidated Screening List Customs Tariff API
  slug: open-international-trade-administration-customs-tariff-api
- collection_type: open
  name: International Trade Administration Data Services Consolidated Screening List De Minimis API
  slug: open-international-trade-administration-de-minimis-api
- collection_type: open
  name: International Trade Administration Data Services Consolidated Screening List Market Intelligence API
  slug: open-international-trade-administration-market-intelligence-api
- collection_type: open
  name: International Trade Administration Data Services Consolidated Screening List Trade Events API
  slug: open-international-trade-administration-trade-events-api
- collection_type: open
  name: International Trade Administration Data Services API
  slug: open-international-trade-administration
common:
- group: commercial
  href: https://artifacts.apis.io/international-trade-administration/plans/international-trade-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/international-trade-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/international-trade-administration/rate-limits/international-trade-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/international-trade-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/international-trade-administration/finops/international-trade-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/international-trade-administration-finops.yml
- group: other
  href: https://artifacts.apis.io/international-trade-administration/capabilities/international-trade-administration-capability-edges.yml
  title: International Trade Administration Business Capability Map
  type: CapabilityMap
  url: capabilities/international-trade-administration-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/international-trade-administration/agentic-access/international-trade-administration-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/international-trade-administration-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/international-trade-administration/security/international-trade-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/international-trade-administration-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/international-trade-administration/authentication/international-trade-administration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/international-trade-administration-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/InternationalTradeAdministration
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/international-trade-administration
- group: start
  title: ''
  type: Portal
  url: https://developer.trade.gov
- group: company
  title: ''
  type: Website
  url: https://www.trade.gov
- group: docs
  title: ''
  type: Documentation
  url: https://developer.trade.gov
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.trade.gov/getting-started
- group: start
  title: ''
  type: Signup
  url: https://developer.trade.gov/user/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.trade.gov/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://developer.trade.gov/contact
- group: commercial
  href: https://artifacts.apis.io/international-trade-administration/terms/international-trade-administration-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/international-trade-administration-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/international-trade-administration/eligibility/international-trade-administration-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/international-trade-administration-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/international-trade-administration/data-license/international-trade-administration-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/international-trade-administration-data-license.yml
created: '2024-12-03'
description: The International Trade Administration (ITA) creates prosperity by strengthening the international competitiveness of U.S. industry, promoting trade and investment, and ensuring fair trade and compliance with trade laws and agreements. ITA's Data Services Platform provides authoritative APIs for U.S. exporting and international trade including the Consolidated Screening List, Country Commercial Guides, Market Intelligence, Trade Events, Customs Tariff lookups, and De Minimis thresholds.
finops:
- has_sources: false
  method: generated
  name: International Trade Administration Finops
  primary_unit: request
  service_category: API
  slug: international-trade-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/international-trade-administration.png
layout: provider
modified: '2026-05-19'
name: International Trade Administration
nav: Providers
network: true
overview: 'International Trade Administration publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Consolidated Screening List API, Country Commercial Guides API, Customs Tariff API, and 3 more. Tagged areas include Compliance, Customs, Export, Federal Government, and International Business.


  The International Trade Administration catalog on APIs.io includes 1 Spectral governance ruleset.


  International Trade Administration''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, support, and 13 more developer resources.'
plans:
- name: International Trade Administration Plans Pricing
  plan_count: 3
  slug: international-trade-administration-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: International Trade Administration Rate Limits
  slug: international-trade-administration-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: International Trade Administration API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: international-trade-administration-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 13.3
      score: 13.7
      weight: 0.15
    base: 35.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.61
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 55.7
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/international-trade-administration/international-trade-administration-2026-06-20T183459.png
security:
- kind: authentication
  name: International Trade Administration Authentication
  slug: international-trade-administration-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: International Trade Administration Domain Security
  slug: international-trade-administration-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: international-trade-administration
tags:
- Compliance
- Customs
- Export
- Federal Government
- International Business
- Screening List
- Tariffs
- Trade
- Trade Data
- Trade Events
website: https://www.trade.gov
---
