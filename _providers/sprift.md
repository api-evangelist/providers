---
access_model:
  confidence: high
  label: Paid subscription · Book a demo, then request API access from Customer Success · Additional agreement may apply
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - documentation
  - knowledge-base
  - openapi
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Sprift Agentic Access
  operation_count: 27
  slug: sprift-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 1
apis:
- description: The API family Sprift advertises on its Data and API product page, recorded here as advertised and NOT as verified. The page names ten REST endpoint paths — /api/v2/property/{uprn} (300 data point pro
  name: Sprift Data and API (v2, advertised)
  slug: sprift-data-and-api-v2
- baseURL: https://sprift.com/dashboard/api/v1
  baseurl_source: declared
  description: The Home API from Sprift — 1 operation(s) for home.
  name: Sprift Home API
  slug: sprift-home-api
- baseURL: https://sprift.com/dashboard/api/v1
  baseurl_source: declared
  description: The Insider API from Sprift — 2 operation(s) for insider.
  name: Sprift Insider API
  slug: sprift-insider-api
- baseURL: https://sprift.com/dashboard/api/v1
  baseurl_source: declared
  description: The Property API from Sprift — 10 operation(s) for property.
  name: Sprift Property API
  slug: sprift-property-api
- baseURL: https://sprift.com/dashboard/api/v1
  baseurl_source: declared
  description: The Property V2 API from Sprift — 8 operation(s) for property v2.
  name: Sprift Property V2 API
  slug: sprift-property-v2-api
- baseURL: https://sprift.com/dashboard/api/v1
  baseurl_source: declared
  description: The Search API from Sprift — 3 operation(s) for search.
  name: Sprift Search API
  slug: sprift-search-api
- baseURL: https://sprift.com/dashboard/api/v1
  baseurl_source: declared
  description: The Share API from Sprift — 1 operation(s) for share.
  name: Sprift Share API
  slug: sprift-share-api
- baseURL: https://sprift.com/dashboard/api/v1
  baseurl_source: declared
  description: The User API from Sprift — 2 operation(s) for user.
  name: Sprift User API
  slug: sprift-user-api
arazzos:
- description: Resolve a held address to a UPRN and Sprift property ID, then enrich with EPC, council tax, nearby schools, nearby transport, TV availability and imagery.
  name: Sprift — enrich a CRM record with property data
  slug: sprift-crm-enrichment
- description: Read active and withdrawn market stock for a UK postcode outcode from the Sprift Insider surface.
  name: Sprift — market activity for a postcode outcode
  slug: sprift-market-intelligence
- description: Resolve a UK postcode to a UPRN and pull the Material Information disclosure set for it.
  name: Sprift — Material Information for a UK property
  slug: sprift-material-information
- description: Resolve a UK postcode to a UPRN, generate a Sprift property report for it, and create a shareable link to that report.
  name: Sprift — address to shareable property report
  slug: sprift-property-report
- description: Resolve a UPRN to Sprift's internal property ID, then collect the price estimate, unified comparables, recently sold evidence and live for-sale stock.
  name: Sprift — valuation evidence pack
  slug: sprift-valuation-evidence
artifact_total: 24
asyncapis:
- description: ''
  name: Sprift Webhooks
  slug: sprift-webhooks
collections:
- collection_type: open
  name: Sprift API
  slug: open-sprift
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://sprift.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/sprift/agentic-access/sprift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sprift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sprift/security/sprift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sprift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sprift/authentication/sprift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sprift-authentication.yml
- group: design
  href: https://artifacts.apis.io/sprift/conventions/sprift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sprift-conventions.yml
- group: design
  href: https://artifacts.apis.io/sprift/errors/sprift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sprift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sprift/lifecycle/sprift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sprift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sprift/conformance/sprift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sprift-conformance.yml
- group: design
  href: https://artifacts.apis.io/sprift/data-model/sprift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sprift-data-model.yml
- group: design
  href: https://artifacts.apis.io/sprift/components/sprift-components.yml
  title: ''
  type: Components
  url: components/sprift-components.yml
- group: design
  href: https://artifacts.apis.io/sprift/asyncapi/sprift-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sprift-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sprift/mcp/sprift-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sprift-mcp.yml
- group: build
  href: https://artifacts.apis.io/sprift/mcp/sprift-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sprift-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sprift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sprift/llms/sprift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sprift-llms.txt
- group: other
  href: https://artifacts.apis.io/sprift/overlays/sprift-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sprift-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sprift/arazzo/sprift-property-report.yml
  title: Address to shareable property report
  type: Arazzo
  url: arazzo/sprift-property-report.yml
- group: design
  href: https://artifacts.apis.io/sprift/arazzo/sprift-material-information.yml
  title: Material Information for a UK property
  type: Arazzo
  url: arazzo/sprift-material-information.yml
- group: design
  href: https://artifacts.apis.io/sprift/arazzo/sprift-valuation-evidence.yml
  title: Valuation evidence pack
  type: Arazzo
  url: arazzo/sprift-valuation-evidence.yml
- group: design
  href: https://artifacts.apis.io/sprift/arazzo/sprift-market-intelligence.yml
  title: Market activity for a postcode outcode
  type: Arazzo
  url: arazzo/sprift-market-intelligence.yml
- group: design
  href: https://artifacts.apis.io/sprift/arazzo/sprift-crm-enrichment.yml
  title: Enrich a CRM record with property data
  type: Arazzo
  url: arazzo/sprift-crm-enrichment.yml
- group: company
  title: ''
  type: Website
  url: https://sprift.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sprift.com/data-and-api
- group: docs
  title: ''
  type: APIReference
  url: https://sprift.com/dashboard/api-doc/
- group: docs
  title: ''
  type: OpenAPI
  url: https://sprift.com/dashboard/api-doc/sprift.json
- group: auth
  title: ''
  type: Authentication
  url: https://sprift.com/en/livechatacademy/api-key
- group: start
  title: ''
  type: Login
  url: https://sprift.com/dashboard/login
- group: start
  title: ''
  type: GettingStarted
  url: https://sprift.com/data-and-api
- group: commercial
  title: ''
  type: Pricing
  url: https://sprift.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sprift.com/terms-and-conditions
- group: start
  title: ''
  type: Demo
  url: https://sprift.com/book-demo-sprift
- group: operate
  title: ''
  type: Support
  url: https://sprift.com/academy
- group: company
  title: ''
  type: Partners
  url: https://sprift.com/partnerships
- group: company
  title: ''
  type: About
  url: https://sprift.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://sprift.com/blog
- group: operate
  title: ''
  type: Contact
  url: https://sprift.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sprift.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sprift
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sprift/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SpriftProperty/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/SpriftProperty/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/spriftproperty/
- group: commercial
  href: https://artifacts.apis.io/sprift/terms/sprift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sprift-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sprift/privacy/sprift-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sprift-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sprift/eligibility/sprift-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sprift-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sprift/ai-preferences/sprift-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sprift-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sprift/data-license/sprift-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sprift-data-license.yml
created: '2026-07-26'
description: 'Sprift is a United Kingdom property data aggregator, operated by Sprift Technologies Ltd and founded in 2016 by Matt Gilpin, that assembles up to 300 data points on more than 30 million UK residential properties from public and private sources — Royal Mail, Ordnance Survey, the Environment Agency, HM Land Registry, Ofcom, Historic England, Ofsted, Google Maps, the Valuation Office Agency and the ONS — and links every one of them to a UPRN, the UK''s definitive property identifier. It sells that layer to estate and letting agents, surveyors, mortgage professionals, conveyancers and investors as shareable property dashboards, branded reports, Material Information packs, comparables, off-market prospecting and market intelligence. In a market with no MLS, Sprift occupies the aggregation seam: it does not own listings (Rightmove and Zoopla do) and it does not originate records (HM Land Registry and Ordnance Survey do), it enriches and resells the join between them. Its API posture
  is genuinely documented but commercially gated. A public, unauthenticated Swagger UI at sprift.com/dashboard/api-doc serves a real Swagger 2.0 contract (sprift.json, version 1.3.9, 27 paths, 76 definitions) for the v1 API at https://sprift.com/dashboard/api/v1, harvested verbatim here — that is the only machine-readable contract Sprift publishes. Every operation in it requires a SPRIFT-API-KEY header, and the API base returns HTTP 401 to anonymous callers. There is no self-serve signup anywhere: /dashboard/register and /dashboard/signup both return 404, pricing is not published, and Sprift''s own knowledge base instructs prospective API users to email Customer Success with their company, use case and target systems for review, noting that access "may require an additional agreement depending on your subscription". A larger v2 API family is advertised on the Data and API product page with named endpoint paths, webhook alerts and bulk queries, but no contract for it is published and no host
  for it was confirmed. No RESO Web API or Data Dictionary certification, no OData service root or $metadata document, and no Universal Property Identifier appears anywhere in Sprift''s surface — RESO is a North American, NAR-driven construct and the UK has no MLS to certify against. The UK''s standards seam is instead the Open Property Data Association and its Property Data Trust Framework, of which Sprift claims founding and accredited membership. Sprift publishes no open data of its own; the open UK property layer belongs to HM Land Registry and Ordnance Survey, which are among its inputs.'
layout: provider
modified: '2026-10-06'
name: Sprift
nav: Providers
network: true
overview: 'Sprift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Home API, Insider API, Property API, and 5 more. Tagged areas include Real Estate, United Kingdom, PropTech, Property Data, and Property Listings.


  The Sprift catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sprift''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 40 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Sprift API Rules
  rule_count: 47
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 3
  slug: sprift-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.31
  coverage:
    artifact_dirs: 33
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 36.6
    discoverability: 60.7
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sprift/sprift-2026-08-17T082046.png
security:
- kind: authentication
  name: Sprift Authentication
  slug: sprift-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Sprift Domain Security
  slug: sprift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Read UK market activity for a postcode area
  slug: sprift-market-intelligence
  url: https://artifacts.apis.io/sprift/skills/sprift-market-intelligence.md
- name: Pull Material Information for a UK property
  slug: sprift-material-information
  url: https://artifacts.apis.io/sprift/skills/sprift-material-information.md
- name: Enrich a CRM record with Sprift property data
  slug: sprift-property-enrichment
  url: https://artifacts.apis.io/sprift/skills/sprift-property-enrichment.md
- name: Generate and share a Sprift property report
  slug: sprift-property-report
  url: https://artifacts.apis.io/sprift/skills/sprift-property-report.md
- name: Assemble valuation evidence for a UK property
  slug: sprift-valuation-evidence
  url: https://artifacts.apis.io/sprift/skills/sprift-valuation-evidence.md
slug: sprift
tags:
- Real Estate
- United Kingdom
- PropTech
- Property Data
- Property Listings
- Valuation
- AVM
- Land Registry
- Conveyancing
- Rentals
- Mortgage
website: https://sprift.com/
---
