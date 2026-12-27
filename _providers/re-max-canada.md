---
access_model:
  confidence: high
  label: No published API programme · Listing data licensed through CREA/boards
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - probes
  - terms-of-use
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the RE/MAX Canada website at blog.remax.ca: the route index of the site''s content management system, catalogued as one site surface rather than as separate A'
  name: RE/MAX Canada Website (WordPress REST)
  slug: blog-remax-ca-website-wordpress-rest
artifact_total: 4
collections:
- collection_type: open
  name: API Collection
  slug: open-re-max-canada-blog-wp-json-index
common:
- group: auth
  href: https://artifacts.apis.io/re-max-canada/security/re-max-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/re-max-canada-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/re-max-canada/authentication/re-max-canada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/re-max-canada-authentication.yml
- group: design
  href: https://artifacts.apis.io/re-max-canada/conventions/re-max-canada-conventions.yml
  title: ''
  type: Conventions
  url: conventions/re-max-canada-conventions.yml
- group: design
  href: https://artifacts.apis.io/re-max-canada/errors/re-max-canada-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/re-max-canada-problem-types.yml
- group: design
  href: https://artifacts.apis.io/re-max-canada/lifecycle/re-max-canada-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/re-max-canada-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/re-max-canada/conformance/re-max-canada-conformance.yml
  title: ''
  type: Conformance
  url: conformance/re-max-canada-conformance.yml
- group: agent
  href: https://artifacts.apis.io/re-max-canada/llms/re-max-canada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/re-max-canada-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.remax.ca/
- group: company
  title: ''
  type: Website
  url: https://www.remax.ca/fr/
- group: company
  title: ''
  type: Blog
  url: https://blog.remax.ca/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.remax.ca/feed/
- group: company
  title: ''
  type: Website
  url: https://franchise.remax.ca/
- group: company
  title: ''
  type: Website
  url: https://join.remax.ca/
- group: company
  title: ''
  type: Website
  url: https://agentbrokerhub.remax.ca/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.remax.ca/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.remax.ca/privacy-notice/
- group: company
  title: ''
  type: Website
  url: https://www.remax.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/remax-canada
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/remaxcanada
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/remaxcanada/
- group: auth
  title: ''
  type: Authentication
  url: https://blog.remax.ca/wp-admin/authorize-application.php
- group: commercial
  href: https://artifacts.apis.io/re-max-canada/terms/re-max-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/re-max-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/re-max-canada/privacy/re-max-canada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/re-max-canada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/re-max-canada/eligibility/re-max-canada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/re-max-canada-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/re-max-canada/ai-preferences/re-max-canada-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/re-max-canada-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/re-max-canada/data-license/re-max-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/re-max-canada-data-license.yml
created: '2026-07-26'
description: 'RE/MAX Canada is the Canadian arm of RE/MAX, LLC, operating the remax.ca consumer portal in English and French and franchising RE/MAX brokerages across the country. Since RE/MAX Holdings closed its USD 235 million purchase of the RE/MAX INTEGRA North America regions on 2021-07-21, the Ontario-Atlantic and Western Canada regions are company-owned regions of RE/MAX, LLC, folded into RE/MAX Canada; Quebec is served separately and remax.ca robots.txt explicitly disallows /qc and /quebec. Its home market is Canada, and it sits in the value chain as a brokerage franchisor and consumer portal operator rather than as a data owner. Canadian residential listing content is cooperatively controlled by CREA and the member boards through REALTOR.ca and the Data Distribution Facility, so RE/MAX Canada displays MLS content it licenses rather than publishes; the remax.ca footer carries CREA''s MLS trademark notice, and the site''s home price estimates are supplied by Teranet Inc. under a personal-use-only
  licence that forbids commercial use, resale, external distribution and sublicensing even though Teranet''s own inputs derive from public records collected by the Province of Ontario, the Province of Manitoba and the British Columbia Assessment Authority. Its API posture is recorded here honestly: there is no developer portal, no published API programme, no OpenAPI, Swagger, GraphQL or OData $metadata document, and no RESO Web API or Data Dictionary certification — a case-insensitive search of the full RESO certification directory returns zero RE/MAX matches, while 30 Canadian boards and pooled platforms do appear there. developer.remax.ca, developers.remax.ca and docs.remax.ca are wildcard DNS artifacts pointing at the kvCORE platform, proven by a control probe; api.remax.ca is a real AWS load balancer that 301-redirects every path to www.remax.ca; and the remax.ca terms of use prohibit crawlers, scripts and other automated devices outright. The only anonymously callable machine-readable
  RE/MAX Canada surface found is the default WordPress REST API on its WordPress VIP-hosted blog — content, not property data.'
image: https://static-images.remax.ca/next-assets/open-graph-logo/REMAX_Residential_og.png
layout: provider
modified: '2026-07-26'
name: RE/MAX Canada
nav: Providers
network: true
overview: 'RE/MAX Canada is listed with 1 API on the [APIs.io](https://apis.io/) network: Website (WordPress REST). Tagged areas include Real Estate, Canada, Brokerage, Property Listings, and MLS.


  RE/MAX Canada''s developer surface includes authentication, engineering blog, and 24 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.8
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.8
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/re-max-canada/re-max-canada-2026-10-11T124910.png
security:
- kind: authentication
  name: RE/MAX Canada Authentication
  slug: re-max-canada-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: RE/MAX Canada Domain Security
  slug: re-max-canada-domain-security
  summary_line: TLSv1.3 · DMARC
slug: re-max-canada
tags:
- Real Estate
- Canada
- Brokerage
- Property Listings
- MLS
- RESO
- IDX
- PropTech
- Land Registry
- Valuation
- Rentals
- Franchising
website: https://www.remax.ca/
---
