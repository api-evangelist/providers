---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/veesion/plans/veesion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/veesion-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/veesion/rate-limits/veesion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/veesion-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://veesion.io/en/
- group: company
  title: ''
  type: Blog
  url: https://veesion.io/en/blog-veesion/
- group: operate
  title: ''
  type: Support
  url: https://veesion.io/en/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veesion.io/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veesion.io/en/legal/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/veesion-io
- group: start
  title: ''
  type: CustomerPortal
  url: https://portal.veesion.io/
- group: auth
  href: https://artifacts.apis.io/veesion/conformance/veesion-conformance.yml
  title: ''
  type: Compliance
  url: conformance/veesion-conformance.yml
- group: auth
  href: https://artifacts.apis.io/veesion/security/veesion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veesion-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/veesion/terms/veesion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/veesion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/veesion/privacy/veesion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/veesion-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/veesion/data-license/veesion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/veesion-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: 'Veesion ships AI shoplifting detection as an installed end-user product for store staff — a mobile alert app plus an on-site appliance — and publishes no developer surface at all: the word "API" does not appear in the copy of any of the 157 pages in its own sitemap, and every contract-discovery probe (OpenAPI, Swagger, GraphQL, WSDL, MCP tools/list, A2A agent card) missed on veesion.io, www.veesion.io, portal.veesion.io, veesion.pro and demo.veesion.io.'
  evidence:
  - status: 404
    url: https://veesion.io/llms.txt
  - status: 404
    url: https://veesion.io/openapi.json
  - status: 404
    url: https://veesion.io/.well-known/agent-card.json
  - status: 404
    url: https://veesion.io/.well-known/security.txt
  - status: 404
    url: https://veesion.io/en/pricing/
  - status: 401
    url: https://veesion.io/wp-json/
  - status: 404
    url: https://veesion.pro/openapi.json
  - status: 200
    url: https://veesion.io/page-sitemap1.xml
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: Veesion is a French computer-vision company that sells AI-powered shoplifting detection to retailers. Its gesture-recognition models run against a store's existing CCTV cameras — either on a compact on-site server or through a serverless integration — and analyse body movement and concealment behaviour rather than faces, so no biometric identification is performed. When a pattern associated with theft is recognised, the store team receives a short video alert in a mobile app for review. Founded in 2018 and headquartered in Bordeaux, France (Veesion SAS, RCS Nanterre 838 664 274), the company operates across supermarkets, hypermarkets, pharmacies and independent retail stores in more than 25 countries, and raised a EUR 38M Series B to expand its AI-powered loss-prevention platform. Veesion is sold as an end-user product through a direct and partner sales motion; it publishes no public developer program, API reference, SDK or machine-readable contract.
image: https://veesion.io/wp-content/uploads/2023/06/veesion_gradiente.png
layout: provider
modified: '2026-09-02'
name: Veesion
nav: Providers
network: true
overview: 'Veesion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Computer Vision, Video Surveillance, and Retail.


  Veesion''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Veesion Plans Pricing
  plan_count: 0
  slug: veesion-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Veesion Rate Limits
  slug: veesion-rate-limits
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 16.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/veesion/veesion-2026-10-11T132822.png
security:
- kind: domain-security
  name: Veesion Domain Security
  slug: veesion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: veesion
tags:
- Company
- Artificial Intelligence
- Computer Vision
- Video Surveillance
- Retail
- Loss Prevention
- Physical Security
- Gesture Recognition
- France
website: https://veesion.io/en/
---
