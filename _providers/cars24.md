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
  band: agent-aware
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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cars24.com/news/
- group: company
  title: ''
  type: Website
  url: https://www.cars24.com
- group: company
  title: ''
  type: About
  url: https://www.cars24.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://autonauts.cars24.com/
- group: operate
  title: ''
  type: Support
  url: https://www.cars24.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cars24.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cars24.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://www.cars24.com/careers/
- group: agent
  href: https://artifacts.apis.io/cars24/llms/cars24-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cars24-llms.txt
- group: agent
  href: https://artifacts.apis.io/cars24/well-known/cars24-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cars24-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cars24/security/cars24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cars24-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cars24/security/cars24-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cars24-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cars24.com/security/
- group: commercial
  href: https://artifacts.apis.io/cars24/terms/cars24-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cars24-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cars24/privacy/cars24-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cars24-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cars24/eligibility/cars24-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cars24-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cars24/ai-preferences/cars24-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cars24-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cars24/data-license/cars24-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cars24-data-license.yml
created: '2026-07-17'
description: Cars24 (CARS24 Services Private Limited) is one of India's largest auto-tech companies and an online marketplace for buying and selling used cars, operating across India, the UAE, and Australia. Founded in 2015 and headquartered in Gurgaon, Haryana, Cars24 is an RBI-registered NBFC that combines a used-car transaction platform with financing, insurance, and vehicle-management services. Its offerings include buying and selling pre-owned cars with 300+ point inspections, fixed transparent pricing, warranties, and doorstep delivery; AI-driven used-car valuation; new-car discovery; traffic challan checking and payment; pre-delivery inspections across 220+ cities; vehicle history and service-history reports; car scrapping; FASTag recharge; and used-car loans, loan-against-car, and personal-loan products through Bikes24, Insure24, and related brands. Cars24 is backed by SoftBank Vision Fund and 500 Global. It is a consumer platform and does not publish a public developer API; this
  profile captures its identity, agent-facing llms.txt, and security posture.
image: https://www.cars24.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.cars24.com over HTTP; 2 tools listed.
  name: Cars24 MCP Server
  slug: cars24
modified: '2026-10-06'
name: Cars24
nav: Providers
network: true
overview: 'Cars24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Used Cars, Marketplace, and Auto Finance.


  Cars24''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 15.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cars24/cars24-2026-10-11T184145.png
security:
- kind: domain-security
  name: Cars24 Domain Security
  slug: cars24-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cars24 Vulnerability Disclosure
  slug: cars24-vulnerability-disclosure
  summary_line: contact published
slug: cars24
tags:
- Company
- Automotive
- Used Cars
- Marketplace
- Auto Finance
- Vehicle Inspection
- Fintech
- India
- E-Commerce
website: https://www.cars24.com
---
