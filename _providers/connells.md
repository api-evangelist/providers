---
access_model:
  confidence: high
  label: No published developer surface · lender-panel and commercial integration only · an undocumented anonymous read-only JSON surface exists at www.connells.co.uk/api but is not offered, documented or supported
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - probes
  - website
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Connells Group Agentic Access
  operation_count: 7
  slug: connells-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://www.connells.co.uk/api
  baseurl_source: declared
  description: Connells branch (office) directory.
  name: Connells Group Branches API
  slug: connells-branches-api
- baseURL: https://www.connells.co.uk/api
  baseurl_source: declared
  description: Geographic locations and place-name lookup.
  name: Connells Group Locations API
  slug: connells-locations-api
- baseURL: https://www.connells.co.uk/api
  baseurl_source: declared
  description: Connells staff directory.
  name: Connells Group People API
  slug: connells-people-api
- baseURL: https://www.connells.co.uk/api
  baseurl_source: declared
  description: Published customer testimonials.
  name: Connells Group Testimonials API
  slug: connells-testimonials-api
artifact_total: 17
collections:
- collection_type: open
  name: Connells Website JSON API (undocumented)
  slug: open-connells-website
common:
- group: agent
  href: https://artifacts.apis.io/connells/mcp/connells-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/connells-mcp.yml
- group: agent
  href: https://artifacts.apis.io/connells/agentic-access/connells-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connells-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/connells/security/connells-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connells-domain-security.yml
- group: docs
  href: https://artifacts.apis.io/connells/openapi/_original/connells-website-openapi.yml
  title: Connells Website JSON API (API Evangelist derived)
  type: OpenAPI
  url: openapi/_original/connells-website-openapi.yml
- group: build
  href: https://artifacts.apis.io/connells/examples/_index.yml
  title: Captured live response examples
  type: Examples
  url: examples/_index.yml
- group: auth
  href: https://artifacts.apis.io/connells/authentication/connells-authentication.yml
  title: Authentication profile (none required)
  type: Authentication
  url: authentication/connells-authentication.yml
- group: operate
  href: https://artifacts.apis.io/connells/rate-limits/connells-rate-limits.yml
  title: Observed rate limits
  type: RateLimits
  url: rate-limits/connells-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/connells/errors/connells-problem-types.yml
  title: Observed error catalogue
  type: ErrorCatalog
  url: errors/connells-problem-types.yml
- group: design
  href: https://artifacts.apis.io/connells/conventions/connells-conventions.yml
  title: API conventions
  type: Conventions
  url: conventions/connells-conventions.yml
- group: design
  href: https://artifacts.apis.io/connells/data-model/connells-data-model.yml
  title: Derived data model
  type: DataModel
  url: data-model/connells-data-model.yml
- group: design
  href: https://artifacts.apis.io/connells/lifecycle/connells-lifecycle.yml
  title: Lifecycle posture
  type: Lifecycle
  url: lifecycle/connells-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/connells/conformance/connells-conformance.yml
  title: Standards conformance and regulatory registrations
  type: Conformance
  url: conformance/connells-conformance.yml
- group: auth
  title: Required disclosures — FCA, ICO, Property Ombudsman, Modern Slavery Act
  type: Compliance
  url: https://www.connellsgroup.co.uk/required-disclosures-inc-modern-slavery-act-statement/
- group: build
  href: https://artifacts.apis.io/connells/packages/connells-packages.yml
  title: First-party packages
  type: Packages
  url: packages/connells-packages.yml
- group: agent
  href: https://artifacts.apis.io/connells/llms/connells-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/connells-llms.txt
- group: agent
  href: https://artifacts.apis.io/connells/skills/_index.yml
  title: Agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: Legal Notices — Terms and Conditions
  type: TermsOfService
  url: https://www.connellsgroup.co.uk/legal-notices/
- group: company
  title: ''
  type: Website
  url: https://www.connellsgroup.co.uk/
- group: company
  title: Connells Estate Agents
  type: Website
  url: https://www.connells.co.uk/
- group: company
  title: Countrywide
  type: Website
  url: https://www.countrywide.co.uk/
- group: company
  title: Hamptons
  type: Website
  url: https://www.hamptons.co.uk/
- group: company
  title: Sequence Home
  type: Website
  url: https://www.sequencehome.co.uk/
- group: company
  title: Connells Survey & Valuation
  type: Website
  url: https://www.connells-surveyors.co.uk/
- group: other
  title: Connells Properties for Sale
  type: PropertySearch
  url: https://www.connells.co.uk/properties/sales
- group: other
  title: Connells Properties to Let
  type: PropertySearch
  url: https://www.connells.co.uk/properties/lettings
- group: other
  title: Connells Group Research — Our Data
  type: Research
  url: https://www.connellsgroup.co.uk/research/our-data/
- group: company
  title: Connells Group News
  type: Blog
  url: https://www.connellsgroup.co.uk/news/
- group: operate
  title: ''
  type: Contact
  url: https://www.connellsgroup.co.uk/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://www.connellsgroup.co.uk/careers/work-with-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connellsgroup.co.uk/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.connellsgroup.co.uk/cookie-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/connells-group
- group: other
  title: Skipton Building Society
  type: ParentCompany
  url: https://www.skipton.co.uk/
- group: commercial
  href: https://artifacts.apis.io/connells/terms/connells-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connells-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connells/eligibility/connells-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connells-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/connells/ai-preferences/connells-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/connells-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/connells/data-license/connells-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/connells-data-license.yml
created: '2026-07-26'
description: 'Connells Limited, trading as Connells Group, is the United Kingdom''s largest estate agency and property services group, headquartered at Cumbria House in Leighton Buzzard, Bedfordshire, and a wholly owned subsidiary of Skipton Building Society. It states 1,200+ branches, 16,000+ colleagues, more than 80 local brands including Connells, Countrywide, Hamptons, Sequence, Bairstow Eves, Fox & Sons, John D Wood & Co, Gascoigne Halman and Blundells, roughly 115,000 property sales a year and about 10% market share, 165,000+ managed tenancies and £33bn+ of arranged mortgage lending. It occupies almost the entire residential value chain at once: estate agency, residential and corporate lettings, new homes, land and planning, auctions, surveys and valuations, conveyancing, mortgage services, asset management, affordable housing, EPCs and inventories, commercial agency and a research and consultancy practice. Its home market is the United Kingdom, where there is no MLS and no cooperative
  listing standard — residential stock reaches consumers through the Rightmove and Zoopla portal duopoly by way of agency CRM and website software rather than a shared pool, and Connells'' own consumer property sites are built on the Homeflow platform. Its API posture is closed and undocumented. No developer portal exists: developer., developers., api. and docs.connellsgroup.co.uk do not resolve, and /developers, /api, /docs, /openapi.json, /swagger.json, /api-docs and /.well-known/openid-configuration return 404 on both connellsgroup.co.uk and connells.co.uk. It publishes no OpenAPI, no GraphQL, no AsyncAPI, no MCP server and no client SDK — the only first-party package on any public registry is a dormant npm colour-token file for its website. Probing on 2026-07-26 did, however, find a small live JSON surface underneath the consumer site at https://www.connells.co.uk/api: six anonymous read-only Next.js route handlers serving the branch finder, people directory, testimonials wall and place
  autocomplete, plus a seventh (/api/properties) that returns HTTP 500. These are undocumented internal website routes, not a product — unversioned, unsupported, rate limited by Cloudflare, capped at 12 records because no paging parameter works, and carrying application errors inside HTTP 200 bodies. Only connells.co.uk exposes them; the sibling brand sites redirect /api/* away. The group''s 88-URL corporate sitemap contains no developer path — its one /developers/ page is addressed to property developers, not software developers. Integration is real but partner-only: Connells Survey & Valuation advertises delivering "totally integrated panel and risk management technology solutions to lenders" for the 40+ lenders whose valuation panels it manages, and reaches them through third-party platforms such as Cotality''s LenderHub, while Countrywide Surveying Services'' Geoconnect engine is described as connecting internal and external data sources through API integrations it consumes rather than
  publishes. There is no RESO Web API or Data Dictionary certification, no OData $metadata document and no Universal Property Identifier anywhere in the estate — RESO is a North American NAR/MLS mechanism and the UK has no MLS to certify against. Connells publishes no open data either; its research product, covering 88% of UK postcode areas from branch-level proprietary data, is sold through a brochure request and a contact form, and the genuinely open UK property layer belongs to the public sector (HM Land Registry Price Paid Data and Ordnance Survey), not to the brokerage.'
examples:
- key_count: 2
  name: Connells Group Branch By Id Response
  slug: connells-branch-by-id-response
- key_count: 3
  name: Connells Group Branches Response
  slug: connells-branches-response
- key_count: 2
  name: Connells Group Places Search Response
  slug: connells-places-search-response
- key_count: 3
  name: Connells Group Staff Response
  slug: connells-staff-response
- key_count: 3
  name: Connells Group Testimonials Response
  slug: connells-testimonials-response
image: https://www.connellsgroup.co.uk/Assets/images/favicons/apple-icon-180x180.png
layout: provider
modified: '2026-09-16'
name: Connells Group
nav: Providers
network: true
overview: 'Connells Group publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Branches API, Locations API, People API, and 1 more. Tagged areas include Real Estate, United Kingdom, Property Listings, Brokerage, and Estate Agency.


  The Connells Group catalog on APIs.io includes 1 Spectral governance ruleset.


  Connells Group''s developer surface includes code examples, authentication, engineering blog, and 34 more developer resources.'
random_paper: 22
rate_limits:
- limit_count: 0
  name: Connells Group Rate Limits
  slug: connells-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Connells Group API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 2
  slug: connells-rules
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.96
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 17.7
    developer_ergonomics: 15.7
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/connells/connells-2026-08-07T163756.png
security:
- kind: authentication
  name: Connells Group Authentication
  slug: connells-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Connells Group Domain Security
  slug: connells-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Locate a Connells branch and its people
  slug: connells-branch-locator
  url: https://artifacts.apis.io/connells/skills/connells-branch-locator.md
- name: Assemble Connells local market presence
  slug: connells-market-presence
  url: https://artifacts.apis.io/connells/skills/connells-market-presence.md
slug: connells
tags:
- Real Estate
- United Kingdom
- Property Listings
- Brokerage
- Estate Agency
- Rentals
- Valuation
- Conveyancing
- Mortgage
- Property Management
- Auctions
- PropTech
website: https://www.connellsgroup.co.uk/
---
