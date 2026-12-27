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
    agent_skills: documented
    agentic_access: derived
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: HeadOut Agentic Access
  operation_count: 9
  slug: headout-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.headout.com/api/public/v2
  baseurl_source: declared
  description: The Booking API from HeadOut — 2 operation(s) for booking.
  name: HeadOut Booking API
  slug: headout-booking-api
- baseURL: https://www.headout.com/api/public/v2
  baseurl_source: declared
  description: The Categories API from HeadOut — 1 operation(s) for categories.
  name: HeadOut Categories API
  slug: headout-categories-api
- baseURL: https://www.headout.com/api/public/v2
  baseurl_source: declared
  description: The Collections API from HeadOut — 1 operation(s) for collections.
  name: HeadOut Collections API
  slug: headout-collections-api
- baseURL: https://www.headout.com/api/public/v2
  baseurl_source: declared
  description: The Inventory API from HeadOut — 1 operation(s) for inventory.
  name: HeadOut Inventory API
  slug: headout-inventory-api
- baseURL: https://www.headout.com/api/public/v2
  baseurl_source: declared
  description: The Products API from HeadOut — 1 operation(s) for products.
  name: HeadOut Products API
  slug: headout-products-api
- baseURL: https://www.headout.com/api/public/v2
  baseurl_source: declared
  description: The Subcategories API from HeadOut — 1 operation(s) for subcategories.
  name: HeadOut Subcategories API
  slug: headout-subcategories-api
artifact_total: 18
collections:
- collection_type: open
  name: Headout Partner Booking API
  slug: open-headout-booking-api
- collection_type: open
  name: Headout Partner Booking Categories API
  slug: open-headout-categories-api
- collection_type: open
  name: Headout Partner Booking Collections API
  slug: open-headout-collections-api
- collection_type: open
  name: Headout Partner Booking Inventory API
  slug: open-headout-inventory-api
- collection_type: open
  name: Headout Partner Booking Products API
  slug: open-headout-products-api
- collection_type: open
  name: Headout Partner Booking Subcategories API
  slug: open-headout-subcategories-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://newsroom.headout.com/rss/
- group: agent
  href: https://artifacts.apis.io/headout/agentic-access/headout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/headout-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/headout/security/headout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/headout-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://headout.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/headout/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/headout/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/headout/api-docs/tree/master/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/headout/api-docs/wiki/Integration-flow-for-Partners
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/headout
- group: company
  title: ''
  type: Blog
  url: https://www.headout.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.headout.com/help/
- group: start
  title: ''
  type: SignUp
  url: https://partner.headout.com/affiliate/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.headout.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.headout.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/headout/authentication/headout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/headout-authentication.yml
- group: design
  href: https://artifacts.apis.io/headout/conventions/headout-conventions.yml
  title: ''
  type: Conventions
  url: conventions/headout-conventions.yml
- group: design
  href: https://artifacts.apis.io/headout/conventions/headout-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/headout-conventions.yml
- group: design
  href: https://artifacts.apis.io/headout/errors/headout-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/headout-error-codes.yml
- group: design
  href: https://artifacts.apis.io/headout/lifecycle/headout-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/headout-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/headout/lifecycle/headout-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/headout-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/headout/mcp/headout-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/headout-mcp.yml
- group: agent
  href: https://artifacts.apis.io/headout/llms/headout-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/headout-llms.txt
- group: other
  href: https://artifacts.apis.io/headout/overlays/headout-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/headout-partner-overlay.yaml
- group: design
  href: https://artifacts.apis.io/headout/conformance/headout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/headout-conformance.yml
- group: design
  href: https://artifacts.apis.io/headout/data-model/headout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/headout-data-model.yml
- group: start
  href: https://artifacts.apis.io/headout/sandbox/headout-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/headout-sandbox.yml
- group: design
  href: https://artifacts.apis.io/headout/components/headout-components.yml
  title: ''
  type: Components
  url: components/headout-components.yml
- group: agent
  href: https://artifacts.apis.io/headout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/headout/terms/headout-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/headout-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/headout/privacy/headout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/headout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/headout/eligibility/headout-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/headout-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/headout/ai-preferences/headout-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/headout-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/headout/data-license/headout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/headout-data-license.yml
created: '2026-07-17'
description: Headout is a global experiences marketplace that curates and sells tickets to tours, attractions, events, shows and activities across major cities worldwide. For developers, Headout operates a public Partner API (github.com/headout/api-docs) that lets affiliates and resellers browse the catalog (products, categories, collections and subcategories by city and language), pull live inventory and per-person/per-group pricing for a variant, and place bookings through a two-step create-then-capture flow. The API is versioned by URI path (v1 and v2 under /api/public/), authenticates with a Headout-Auth API key (pk_ production / tk_ sandbox), paginates with offset/limit, and returns a structured error envelope. A registrable seatmap iframe component is offered for seat selection. Headout is backed by 500 Global and Version One Ventures.
image: https://cdn-imgix.headout.com/static-pages/logo.png
layout: provider
modified: '2026-10-06'
name: HeadOut
nav: Providers
network: true
overview: 'HeadOut publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Booking API, Categories API, Collections API, and 3 more. Tagged areas include Travel, Tours and Activities, Experience, Attractions, and Ticketing.


  The HeadOut catalog on APIs.io includes 1 Spectral governance ruleset.


  HeadOut''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 26 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: HeadOut API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: headout-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.14
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 15.5
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/headout/headout-2026-07-25T220821.png
security:
- kind: authentication
  name: HeadOut Authentication
  slug: headout-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: HeadOut Domain Security
  slug: headout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Create and capture a booking
  slug: headout-book-and-capture
  url: https://artifacts.apis.io/headout/skills/headout-book-and-capture.md
- name: Browse the catalog and price a variant
  slug: headout-browse-and-price
  url: https://artifacts.apis.io/headout/skills/headout-browse-and-price.md
slug: headout
tags:
- Travel
- Tours and Activities
- Experience
- Attractions
- Ticketing
- Booking
- Marketplace
- Partner API
- Affiliates
- Event
website: https://headout.com
---
