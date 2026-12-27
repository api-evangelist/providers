---
access_model:
  confidence: medium
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://news.andersonsinc.com/press-releases?pagetemplate=rss
- group: company
  title: ''
  type: Website
  url: https://www.andersonsinc.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theandersonsinc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/the-andersons-inc
- group: operate
  title: ''
  type: Support
  url: https://www.andersonsinc.com/contact/contact-information/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.andersonsinc.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.andersonsinc.com/privacy/
- group: agent
  href: https://artifacts.apis.io/andersons/well-known/andersons-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andersons-well-known.yml
- group: auth
  href: https://artifacts.apis.io/andersons/authentication/andersons-authentication.yml
  title: ''
  type: Authentication
  url: authentication/andersons-authentication.yml
- group: auth
  href: https://artifacts.apis.io/andersons/scopes/andersons-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/andersons-scopes.yml
- group: design
  href: https://artifacts.apis.io/andersons/conformance/andersons-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andersons-conformance.yml
- group: auth
  href: https://artifacts.apis.io/andersons/security/andersons-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andersons-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/andersons/plans/andersons-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/andersons-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/andersons/rate-limits/andersons-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/andersons-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/andersons/llms/andersons-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andersons-llms.txt
- group: commercial
  href: https://artifacts.apis.io/andersons/terms/andersons-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/andersons-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/andersons/privacy/andersons-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andersons-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/andersons/eligibility/andersons-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/andersons-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/andersons/data-license/andersons-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/andersons-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: The Andersons ships customer software — the GRAINweb grain portal, the Farm2Market SmartTicket web app and two mobile apps — but only as authenticated end-user products behind an ADFS single sign-on; there is no developer program, no API reference and no machine-readable contract on any of the seven hosts probed, and the corporate sitemap's 49 URLs contain no developer, API or pricing page at all.
  evidence:
  - status: 404
    url: https://www.andersonsinc.com/developers/
  - status: 404
    url: https://www.andersonsinc.com/openapi.json
  - status: 404
    url: https://www.andersonsinc.com/api-docs
  - status: 404
    url: https://www.andersonsgrain.com/swagger/v1/swagger.json
  - status: 404
    url: https://portal.andersonsinc.com/.well-known/agent-card.json
  - status: 200
    url: https://portalauth.andersonsinc.com/adfs/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: 'The Andersons, Inc. (NASDAQ: ANDE) is a diversified North American agribusiness headquartered in Maumee, Ohio and founded in 1947, operating across four segments: Agribusiness / commodity merchandising through The Andersons Trade Group grain elevators and terminals, Nutrient & Industrial through The Andersons Plant Nutrient Group and its turf and specialty products, Renewables through its ethanol production and marketing joint ventures, and premium food and pet-food ingredients. The company publishes NO public developer API, no developer portal, no OpenAPI or other machine-readable contract, and no SDKs. Its customer-facing digital surface is a set of authenticated end-user applications — the GRAINweb grain account portal, the Farm2Market SmartTicket delivery-ticket web app at andersonstickets.com, the AndeConnect and Trade Group mobile apps (the AndeConnect app is operated on the company''s behalf by the ag platform vendor Bushel), and portal.andersonsinc.com account management
  — all federated through an Active Directory Federation Services identity provider at portalauth.andersonsinc.com. Business-to-business integration is handled through EDI and direct merchant relationships rather than a self-service API. NOTE ON IDENTITY: the domain andersons.com belongs to Anderson''s of White Bear Lake, Minnesota, an unrelated prom and school-spirit party-supply retailer; The Andersons, Inc. is at andersonsinc.com.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/andersons.png
layout: provider
modified: '2026-10-06'
name: The Andersons
nav: Providers
network: true
overview: 'The Andersons is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agribusiness, Agriculture, Grain, Commodity Merchandising, and Plant Nutrients.


  The Andersons'' developer surface includes support, authentication, and 17 more developer resources.'
plans:
- name: The Andersons Plans Pricing
  plan_count: 0
  slug: andersons-plans-pricing
press:
- date: ''
  title: The Andersons launches corporate VC arm, Maumee ...
  url: https://agfundernews.com/andersons-launches-corporate-vc-arm-maumee-ventures-invest-agtech
- date: ''
  title: The Andersons, Inc. - Terms of Use
  url: https://www.andersonsinc.com/terms-of-use/
- date: ''
  title: The Andersons reaffirms $7 EPS target by end of 2028 ...
  url: https://seekingalpha.com/news/4587102-the-andersons-reaffirms-7-eps-target-by-end-of-2028-while-guiding-to-225m-2026-capex
- date: ''
  title: The Andersons, Inc. Acquires Majority Ownership ...
  url: https://www.linkedin.com/posts/theandersonsinc_the-andersons-inc-acquires-majority-ownership-activity-7259199698412961792-ouL3
- date: ''
  title: The Andersons, Inc. Reports First Quarter Results
  url: https://www.prnewswire.com/news-releases/the-andersons-inc-reports-first-quarter-results-302762937.html
random_paper: 13
rate_limits:
- limit_count: 0
  name: The Andersons Rate Limits
  slug: andersons-rate-limits
scopes:
- name: The Andersons Scopes
  scope_count: 9
  slug: andersons-scopes
  summary_line: 9 scopes
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 13.2
      score: 25.5
      weight: 0.15
    base: 17.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.41
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andersons/andersons-2026-06-20T171949.png
security:
- kind: authentication
  name: The Andersons Authentication
  slug: andersons-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: The Andersons Domain Security
  slug: andersons-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: andersons
tags:
- Agribusiness
- Agriculture
- Grain
- Commodity Merchandising
- Plant Nutrients
- Fertilizer
- Renewables
- Ethanol
- Food and Feed Ingredients
- Turf and Specialty Products
- Rail Leasing
- Supply Chain
website: https://www.andersonsinc.com/
---
