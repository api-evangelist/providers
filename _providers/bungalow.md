---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://fieldstone.bungalow.com/api/v1/
  baseurl_source: declared
  description: The Applications API from Bungalow — 1 operation(s) for applications.
  name: Bungalow Applications API
  slug: bungalow-applications-api
- baseURL: https://fieldstone.bungalow.com/api/v1/
  baseurl_source: declared
  description: Listings endpoints allow you to get all listings in a market or a singular property. Rooms within properties can become marketable before the room is vacant, generally if there is a known move out occ
  name: Bungalow Listings API
  slug: bungalow-listings-api
- baseURL: https://fieldstone.bungalow.com/api/v1/
  baseurl_source: declared
  conformant_ops: 0
  description: A market is a generalized geographical area that often represents a city (e.g. Seattle, Boston), but can also represent a broader metropolitan area (e.g. Bay Area).
  name: Bungalow Markets API
  slug: bungalow-markets-api
- baseURL: https://fieldstone.bungalow.com/api/v1/
  baseurl_source: declared
  description: These two endpoints will give you everything you need to get booking availability, as well as create a showing at a given property.
  name: Bungalow Showings API
  slug: bungalow-showings-api
artifact_total: 11
asyncapis:
- description: ''
  name: Bungalow Webhooks
  slug: bungalow-webhooks
common:
- group: other
  href: https://artifacts.apis.io/bungalow/capabilities/bungalow-capability-edges.yml
  title: Bungalow Business Capability Map
  type: CapabilityMap
  url: capabilities/bungalow-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bungalow/mcp/bungalow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bungalow-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://bungalow.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fieldstone.bungalow.com/api/v1/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://fieldstone.bungalow.com/api/v1/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://fieldstone.bungalow.com/api/v1/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://fieldstone.bungalow.com/api/v1/docs/#section/Getting-Started
- group: operate
  title: ''
  type: Support
  url: https://bungalow.com/faq
- group: operate
  title: ''
  type: HelpCenter
  url: https://bungalow.com/help
- group: company
  title: ''
  type: Blog
  url: https://bungalow.com/articles
- group: start
  title: ''
  type: SignUp
  url: https://bungalow.com/signup
- group: start
  title: ''
  type: Login
  url: https://bungalow.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bungalow.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bungalow.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://bungalow.com/about
- group: company
  title: ''
  type: Press
  url: https://bungalow.com/press
- group: company
  title: ''
  type: Careers
  url: https://bungalow.com/careers
- group: docs
  href: https://artifacts.apis.io/bungalow/openapi/_original/bungalow-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/bungalow-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/bungalow/overlays/bungalow-openapi-original-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bungalow-openapi-original-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bungalow/authentication/bungalow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bungalow-authentication.yml
- group: design
  href: https://artifacts.apis.io/bungalow/conventions/bungalow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bungalow-conventions.yml
- group: design
  href: https://artifacts.apis.io/bungalow/errors/bungalow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bungalow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bungalow/data-model/bungalow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bungalow-data-model.yml
- group: design
  href: https://artifacts.apis.io/bungalow/lifecycle/bungalow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bungalow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bungalow/conformance/bungalow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bungalow-conformance.yml
- group: design
  href: https://artifacts.apis.io/bungalow/asyncapi/bungalow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bungalow-webhooks.yml
- group: build
  href: https://artifacts.apis.io/bungalow/mcp/bungalow-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bungalow-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bungalow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bungalow/llms/bungalow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bungalow-llms.txt
- group: auth
  href: https://artifacts.apis.io/bungalow/security/bungalow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bungalow-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bungalow/terms/bungalow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bungalow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bungalow/privacy/bungalow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bungalow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bungalow/eligibility/bungalow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bungalow-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bungalow/data-license/bungalow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bungalow-data-license.yml
created: '2026-08-01'
description: Bungalow is a US residential rental platform for single-family homes, operating both a co-living ("Coliving Home") product where individual rooms in a house are leased to separately screened housemates and a whole-home ("Group Home") product leased to a single group. Founded in 2017 by Andrew Collins and Justin McCarty and headquartered in Miami, FL, the company pairs a renter-facing marketplace and mobile app with a homeowner property-management portal and an SFR investment service ("Radar Powered by Bungalow") covering sourcing, underwriting, renovation and management. Bungalow publishes a small, anonymous, read-mostly public REST API — the Bungalow API at fieldstone.bungalow.com — so that third-party listing sites, rental search portals and partner platforms can syndicate its markets and property listings, retrieve showing availability, book a showing, and submit an application source. Authenticated Hotpads and Facebook Catalog XML feeds are offered to approved integration
  partners as a richer alternative, and partners are asked to post lead-capture webhooks back to Bungalow. Active in roughly 23 markets across the United States.
image: https://assets.bungalow.com/home-page/header/header-hero-min.png?h=630&w=1200&auto=format
layout: provider
modified: '2026-09-16'
name: Bungalow
nav: Providers
network: true
overview: 'Bungalow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Applications API, Listings API, Markets API, and 1 more. Tagged areas include Company, Real Estate, Residential Real Estate, Rental Listings, and Property Management.


  The Bungalow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bungalow''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 27 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Bungalow API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: bungalow-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.44
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 49.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 40.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bungalow/bungalow-2026-08-07T162850.png
security:
- kind: authentication
  name: Bungalow Authentication
  slug: bungalow-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Bungalow Domain Security
  slug: bungalow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Book a Bungalow property showing
  slug: bungalow-book-a-showing
  url: https://artifacts.apis.io/bungalow/skills/bungalow-book-a-showing.md
- name: Capture a Bungalow rental lead
  slug: bungalow-capture-a-lead
  url: https://artifacts.apis.io/bungalow/skills/bungalow-capture-a-lead.md
- name: Syndicate Bungalow rental listings
  slug: bungalow-syndicate-listings
  url: https://artifacts.apis.io/bungalow/skills/bungalow-syndicate-listings.md
slug: bungalow
tags:
- Company
- Real Estate
- Residential Real Estate
- Rental Listings
- Property Management
- Co-Living
- Single-Family Rental
- Listings Syndication
- Housing
- PropTech
- Marketplace
website: https://bungalow.com/
---
