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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Bookings API from GetYourGuide — 2 operation(s) for bookings.
  name: GetYourGuide Bookings API
  slug: getyourguide-bookings-api
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Carts API from GetYourGuide — 2 operation(s) for carts.
  name: GetYourGuide Carts API
  slug: getyourguide-carts-api
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Categories API from GetYourGuide — 2 operation(s) for categories.
  name: GetYourGuide Categories API
  slug: getyourguide-categories-api
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Configuration API from GetYourGuide — 2 operation(s) for configuration.
  name: GetYourGuide Configuration API
  slug: getyourguide-configuration-api
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Options API from GetYourGuide — 1 operation(s) for options.
  name: GetYourGuide Options API
  slug: getyourguide-options-api
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Reviews API from GetYourGuide — 1 operation(s) for reviews.
  name: GetYourGuide Reviews API
  slug: getyourguide-reviews-api
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Suppliers API from GetYourGuide — 1 operation(s) for suppliers.
  name: GetYourGuide Suppliers API
  slug: getyourguide-suppliers-api
- baseURL: https://api.getyourguide.com
  baseurl_source: declared
  description: The Tours API from GetYourGuide — 5 operation(s) for tours.
  name: GetYourGuide Tours API
  slug: getyourguide-tours-api
arazzos:
- description: Search the GetYourGuide marketplace, pick a tour option, check availability, then create and confirm a booking via the two-step cart flow.
  name: Search a tour and create a booking
  slug: getyourguide-search-and-book
artifact_total: 21
collections:
- collection_type: open
  name: Partner Api Bookings API
  slug: open-getyourguide-bookings-api
- collection_type: open
  name: Partner Api Bookings Carts API
  slug: open-getyourguide-carts-api
- collection_type: open
  name: Partner Api Bookings Categories API
  slug: open-getyourguide-categories-api
- collection_type: open
  name: Partner Api Bookings Configuration API
  slug: open-getyourguide-configuration-api
- collection_type: open
  name: Partner Api Bookings Options API
  slug: open-getyourguide-options-api
- collection_type: open
  name: Partner Api Bookings Suppliers API
  slug: open-getyourguide-suppliers-api
- collection_type: open
  name: Partner Api Bookings Tours API
  slug: open-getyourguide-tours-api
common:
- group: other
  href: https://artifacts.apis.io/getyourguide/capabilities/getyourguide-capability-edges.yml
  title: GetYourGuide Business Capability Map
  type: CapabilityMap
  url: capabilities/getyourguide-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://getyourguide.com
- group: other
  href: https://artifacts.apis.io/getyourguide/overlays/getyourguide-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getyourguide-partner-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://code.getyourguide.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/getyourguide/partner-api-spec
- group: docs
  title: ''
  type: APIReference
  url: https://code.getyourguide.com/partner-api-spec/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/getyourguide/partner-api-spec/wiki/Getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getyourguide
- group: other
  title: ''
  type: OpenSource
  url: https://code.getyourguide.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getyourguide.careers/category/tech-engineering
- group: operate
  title: ''
  type: Support
  url: https://supply.getyourguide.support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getyourguide.com/terms_of_use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getyourguide.com/privacy_policy/
- group: auth
  title: ''
  type: Security
  url: https://www.getyourguide.com/security
- group: auth
  href: https://artifacts.apis.io/getyourguide/security/getyourguide-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getyourguide-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getyourguide/security/getyourguide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getyourguide-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/getyourguide/well-known/getyourguide-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getyourguide-security.txt
- group: agent
  href: https://artifacts.apis.io/getyourguide/well-known/getyourguide-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getyourguide-well-known.yml
- group: auth
  href: https://artifacts.apis.io/getyourguide/authentication/getyourguide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getyourguide-authentication.yml
- group: design
  href: https://artifacts.apis.io/getyourguide/conventions/getyourguide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getyourguide-conventions.yml
- group: design
  href: https://artifacts.apis.io/getyourguide/errors/getyourguide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getyourguide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getyourguide/data-model/getyourguide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getyourguide-data-model.yml
- group: design
  href: https://artifacts.apis.io/getyourguide/conformance/getyourguide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getyourguide-conformance.yml
- group: design
  href: https://artifacts.apis.io/getyourguide/lifecycle/getyourguide-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getyourguide-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/getyourguide/sandbox/getyourguide-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/getyourguide-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/getyourguide/mcp/getyourguide-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/getyourguide-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getyourguide/llms/getyourguide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getyourguide-llms.txt
- group: agent
  href: https://artifacts.apis.io/getyourguide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getyourguide/arazzo/getyourguide-search-and-book.yml
  title: Search a tour and create a booking
  type: Arazzo
  url: arazzo/getyourguide-search-and-book.yml
- group: commercial
  href: https://artifacts.apis.io/getyourguide/terms/getyourguide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getyourguide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getyourguide/privacy/getyourguide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getyourguide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getyourguide/eligibility/getyourguide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getyourguide-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getyourguide/ai-preferences/getyourguide-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getyourguide-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getyourguide/data-license/getyourguide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getyourguide-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getyourguide/abt-core
created: '2026-07-17'
description: GetYourGuide is a Berlin-based online travel marketplace for booking tours, activities, attraction tickets, and experiences in destinations around the world. Founded in 2009, the company connects travelers with local activity suppliers and operators, and exposes a public Partner API that gives affiliates, agencies, and technology partners programmatic access to the GetYourGuide marketplace catalog — searching tours and activities, retrieving categories, options, availability, price breakdowns, supplier details, and reviews, and creating shopping carts and bookings. The RESTful Partner API uses JSON, is secured over TLS with an API access token (X-ACCESS-TOKEN header), and publishes its OpenAPI specification as open source on GitHub. GetYourGuide is backed by Battery Ventures and SoftBank Vision Fund.
image: https://cdn.getyourguide.com/tf/assets/static/logos/gyg-logo.svg
layout: provider
modified: '2026-09-16'
name: GetYourGuide
nav: Providers
network: true
overview: 'GetYourGuide publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bookings API, Carts API, Categories API, and 5 more. Tagged areas include Company, Travel, Tourism, Tours and Activities, and Marketplace.


  GetYourGuide''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 28 more developer resources.'
random_paper: 29
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.32
  coverage:
    artifact_dirs: 30
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 55.8
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 44.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getyourguide/getyourguide-2026-07-25T215748.png
security:
- kind: authentication
  name: GetYourGuide Authentication
  slug: getyourguide-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GetYourGuide Domain Security
  slug: getyourguide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GetYourGuide Vulnerability Disclosure
  slug: getyourguide-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: Retrieve and cancel a booking
  slug: getyourguide-manage-booking
  url: https://artifacts.apis.io/getyourguide/skills/getyourguide-manage-booking.md
- name: Search a tour and create a booking
  slug: getyourguide-search-and-book
  url: https://artifacts.apis.io/getyourguide/skills/getyourguide-search-and-book.md
slug: getyourguide
tags:
- Company
- Travel
- Tourism
- Tours and Activities
- Marketplace
- Booking
- Experience
- Affiliates
- Partner API
- E-Commerce
website: https://getyourguide.com
---
