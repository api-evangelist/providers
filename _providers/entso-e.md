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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ENTSO-E Agentic Access
  operation_count: 2
  slug: entso-e-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://web-api.tp.entsoe.eu/api
  baseurl_source: declared
  description: Single query endpoint for every Transparency Platform data item. The documentType, processType, and domain parameters select the dataset.
  name: ENTSO-E Market Data Query API
  phrasing_intents:
  - id: queryMarketDocument
    intent: Download Transparency Platform data as XML
    question: How do I download day-ahead prices for a bidding zone?
  - id: queryMarketDocumentPost
    intent: Query transparency platform data in a POST body
    question: Can I send a transparency platform query as an XML request body instead of query parameters?
  phrasing_ops: 2
  slug: entso-e-market-data-query-api
artifact_total: 13
collections:
- collection_type: open
  name: ENTSO-E Transparency Platform RESTful Market Data Query API
  slug: open-entso-e-market-data-query-api
- collection_type: open
  name: ENTSO-E Transparency Platform RESTful API
  slug: open-entso-e
common:
- group: agent
  href: https://artifacts.apis.io/entso-e/agentic-access/entso-e-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entso-e-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/entso-e/security/entso-e-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entso-e-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/entso-e/authentication/entso-e-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entso-e-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/entso-e
- group: company
  title: ''
  type: Website
  url: https://www.entsoe.eu/
- group: start
  title: ''
  type: Portal
  url: https://transparency.entsoe.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://transparencyplatform.zendesk.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/entso-e/plans/entso-e-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entso-e-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/entso-e/rate-limits/entso-e-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/entso-e-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/entso-e/finops/entso-e-finops.yml
  title: ''
  type: FinOps
  url: finops/entso-e-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.entsoe.eu/news/
- group: other
  title: ''
  type: TransparencyPlatform
  url: https://transparency.entsoe.eu/
- group: other
  title: ''
  type: KnowledgeBase
  url: https://transparencyplatform.zendesk.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EnergieID/entsoe-py
- group: docs
  title: ''
  type: PostmanDocumentation
  url: https://documenter.getpostman.com/view/7009892/2s93JtP3F6
- group: other
  title: ''
  type: Registration
  url: https://transparency.entsoe.eu/usrm/user/createPublicUser
- group: operate
  title: ''
  type: Contact
  url: https://www.entsoe.eu/contact/
- group: company
  title: ''
  type: About
  url: https://www.entsoe.eu/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transparency.entsoe.eu/content/static_content/Static%20content/web%20api/Guide.html
- group: other
  title: ''
  type: Email
  url: mailto:transparency@entsoe.eu
created: '2026-07-11'
description: ENTSO-E, the European Network of Transmission System Operators for Electricity, operates the Transparency Platform - the central publication point for pan-European electricity market data under EU Regulation 543/2013. Its free RESTful API returns day-ahead prices, system load, generation, balancing, and cross-border transmission data for every European bidding zone and control area as IEC 62325 XML market documents, selected by coded documentType and processType parameters against a single endpoint.
finops:
- has_sources: true
  method: generated
  name: ENTSO-E Finops
  primary_unit: ''
  service_category: Analytics and Data
  slug: entso-e-finops
  template: false
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/entso-e.png
layout: provider
modified: '2026-08-08'
name: ENTSO-E
nav: Providers
network: true
overview: 'ENTSO-E publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Market Data Query API. Tagged areas include Electricity, Energy, Energy Markets, Day-Ahead Prices, and Balancing.


  The ENTSO-E catalog on APIs.io includes 1 Spectral governance ruleset.


  ENTSO-E''s developer surface includes authentication, developer portal, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: ENTSO-E Plans Pricing
  plan_count: 1
  slug: entso-e-plans-pricing
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 23
rate_limits:
- limit_count: 5
  name: ENTSO-E Rate Limits
  slug: entso-e-rate-limits
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: ENTSO-E API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: entso-e-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 35.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.78
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 41.7
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/entso-e/entso-e-2026-07-25T213441.png
security:
- kind: authentication
  name: ENTSO-E Authentication
  slug: entso-e-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ENTSO-E Domain Security
  slug: entso-e-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: entso-e
tags:
- Electricity
- Energy
- Energy Markets
- Day-Ahead Prices
- Balancing
- Transmission
- Grid Data
- Europe
website: https://www.entsoe.eu/
---
