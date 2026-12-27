---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.cogoport.com
- group: company
  title: ''
  type: Blog
  url: https://www.cogoport.com/en-IN/blogs
- group: operate
  title: ''
  type: Support
  url: https://www.cogoport.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.cogoport.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cogoport.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cogoport.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cogoport
- group: agent
  href: https://artifacts.apis.io/cogoport/llms/cogoport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cogoport-llms.txt
- group: auth
  href: https://artifacts.apis.io/cogoport/security/cogoport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cogoport-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cogoport/terms/cogoport-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cogoport-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cogoport/privacy/cogoport-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cogoport-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cogoport/eligibility/cogoport-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cogoport-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cogoport/ai-preferences/cogoport-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cogoport-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cogoport/data-license/cogoport-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cogoport-data-license.yml
created: '2026-07-17'
description: Cogoport is a global logistics and supply chain platform offering freight booking, customs, trade finance, and supply chain visibility for businesses across ocean, air, and inland transport. It provides ocean (FCL and LCL) and air freight booking with real-time rate discovery, customs clearance and compliance support, trade finance including invoice financing and pay-later solutions, end-to-end shipment tracking, and logistics tools such as an HS Code Finder, container trackers, and shipping cost calculators. Cogoport is backed by Accel and headquartered in India, serving importers and exporters worldwide.
image: https://www.cogoport.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Cogoport
nav: Providers
network: true
overview: 'Cogoport is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Logistics, Freight, and Supply Chain.


  Cogoport''s developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cogoport/cogoport-2026-07-25T210019.png
security:
- kind: domain-security
  name: Cogoport Domain Security
  slug: cogoport-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cogoport
tags:
- Company
- Consumer
- Logistics
- Freight
- Supply Chain
- Shipping
- Trade Finance
- Customs
website: https://www.cogoport.com
---
