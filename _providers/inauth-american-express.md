---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
common:
- group: other
  title: American Express
  type: ParentCompany
  url: https://apis.io/providers/american-express/
- group: start
  title: InAuth Product Overview (Amex for Developers)
  type: DeveloperPortal
  url: https://developer.americanexpress.com/products/inauth/overview
- group: build
  title: American Express on GitHub
  type: GitHubOrganization
  url: https://github.com/americanexpress
- group: agent
  href: https://artifacts.apis.io/inauth-american-express/llms/inauth-american-express-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/inauth-american-express-llms.txt
created: '2026-07-17'
description: InAuth is a mobile-first digital device intelligence and authentication company acquired by American Express in 2018 and now operated within American Express's fraud-management portfolio; its technology also powers Accertify Device Intelligence. The InAuth Security Platform provides persistent device identification (device fingerprinting), malware and criminal-tool detection, rooted/jailbroken-device detection, location and behavioral risk analysis, and transaction risk scoring, delivered primarily through native iOS and Android SDKs embedded in merchant and financial-institution apps. Access is enterprise-gated through the Amex for Developers portal; there is no public self-serve REST API, OpenAPI specification, public package-registry distribution, or InAuth-specific public code repository for the product line.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inauth-american-express.png
layout: provider
modified: '2026-07-19'
name: InAuth (American Express)
nav: Providers
network: true
overview: InAuth (American Express) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Infrastructure, Fraud Prevention, Device Intelligence, and Authentication.
random_paper: 29
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.76
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inauth-american-express/inauth-american-express-2026-07-25T222221.png
slug: inauth-american-express
tags:
- Company
- AI Infrastructure
- Fraud Prevention
- Device Intelligence
- Authentication
- Security
- Mobile SDK
- Risk Management
website: https://developer.americanexpress.com/products/inauth/overview
---
