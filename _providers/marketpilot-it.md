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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-11-21'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: MarketPilot Agentic Access
  operation_count: 47
  slug: marketpilot-it-agentic-access
  summary_line: 47 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.marketpilot.it/v1/ai
  baseurl_source: declared
  description: The Orders API from MarketPilot — 3 operation(s) for orders.
  name: MarketPilot Orders API
  slug: marketpilot-it-orders-api
- baseURL: https://api.marketpilot.it/v1/ai
  baseurl_source: declared
  description: The Point API from MarketPilot — 4 operation(s) for point.
  name: MarketPilot Point API
  slug: marketpilot-it-point-api
- baseURL: https://api.marketpilot.it/v1/ai
  baseurl_source: declared
  description: The Press API from MarketPilot — 5 operation(s) for press.
  name: MarketPilot Press API
  slug: marketpilot-it-press-api
- baseURL: https://api.marketpilot.it/v1/ai
  baseurl_source: declared
  description: The Products API from MarketPilot — 2 operation(s) for products.
  name: MarketPilot Products API
  slug: marketpilot-it-products-api
- baseURL: https://api.marketpilot.it/v1/ai
  baseurl_source: declared
  description: The Public API from MarketPilot — 10 operation(s) for public.
  name: MarketPilot Public API
  slug: marketpilot-it-public-api
- baseURL: https://api.marketpilot.it/v1/ai
  baseurl_source: declared
  description: The Search Places API from MarketPilot — 1 operation(s) for search places.
  name: MarketPilot Search Places API
  slug: marketpilot-it-search-places-api
- baseURL: https://api.marketpilot.it/v1/ai
  baseurl_source: declared
  description: The Support API from MarketPilot — 6 operation(s) for support.
  name: MarketPilot Support API
  slug: marketpilot-it-support-api
- baseURL: https://www.marketpilot.it
  baseurl_source: declared
  description: The Tools API from MarketPilot — 13 operation(s) for tools.
  name: MarketPilot Tools API
  slug: marketpilot-it-tools-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/marketpilot-it/agentic-access/marketpilot-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketpilot-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/marketpilot-it/rules/marketpilot-it-rules.yml
  title: ''
  type: Spectral
  url: rules/marketpilot-it-rules.yml
- group: design
  href: https://artifacts.apis.io/marketpilot-it/json-ld/marketpilot-it-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketpilot-it-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketpilot-it/vocabulary/marketpilot-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketpilot-it-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marketpilot-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marketpilot-it/data-model/marketpilot-it-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketpilot-it-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketpilot-it/errors/marketpilot-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketpilot-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketpilot-it/conformance/marketpilot-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketpilot-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marketpilot-it/llms/marketpilot-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketpilot-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketpilot-it/well-known/marketpilot-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketpilot-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketpilot-it/hosts/marketpilot-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketpilot-it-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marketpilot.it/terms
- group: operate
  title: ''
  type: Support
  url: https://www.marketpilot.it/help
- group: start
  title: ''
  type: SignUp
  url: https://www.marketpilot.it/guide/setup/tmap/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marketpilot.it/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketpilot.it/guide/delivery/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.marketpilot.it/press
- group: company
  title: ''
  type: Blog
  url: https://www.marketpilot.it/guide/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.marketpilot.it/guide/store-open/opening-setup
- group: docs
  title: ''
  type: APIReference
  url: https://www.marketpilot.it/developers
- group: auth
  href: https://artifacts.apis.io/marketpilot-it/authentication/marketpilot-it-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketpilot-it-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marketpilot-it/security/marketpilot-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketpilot-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketpilot.it/
created: '2026-11-17'
description: MarketPilot provides an integrated marketing solution platform for small businesses and brands in South Korea. It offers services such as AI‑driven marketing tools, influencer and PPL campaigns, ranking and analytics for e‑commerce platforms, and automated content creation. The platform supports online sellers, startups, and offline stores, delivering campaign management, market insights, and promotional services through a web portal.
image: https://open-platform-bucket.s3.amazonaws.com/uploads/file/ogimage-20260306_120434-b9edc4c5-2a34-4f84-ba2c-f28e647350ab.jpg
json_schemas:
- name: PressOrderInput
  property_count: 9
  slug: marketpilot-it-press-order-input
jsonld:
- class_count: 2
  name: Marketpilot It Context
  property_count: 11
  slug: marketpilot-it-context
layout: provider
modified: '2026-11-17'
name: MarketPilot
nav: Providers
network: true
overview: 'MarketPilot publishes 8 API contracts indexed on the [APIs.io](https://apis.io/) network, including Orders API, Point API, Press API, and 5 more. Tagged areas include Marketing, Artificial Intelligence, E-Commerce, Small Business, and South Korea.


  The MarketPilot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketPilot''s developer surface includes support, signup flow, pricing, engineering blog, getting-started guide, API reference, authentication, and 16 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: MarketPilot API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 4
  slug: marketpilot-it-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    base: 37.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 52.2
    developer_ergonomics: 39.9
    discoverability: 67.9
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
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
    score: 17.3
  schema_version: 0.28.1
  scored_at: '2026-11-21'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MarketPilot Authentication
  slug: marketpilot-it-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MarketPilot Domain Security
  slug: marketpilot-it-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: marketpilot-it-create-press-release
  slug: marketpilot-it-create-press-release
slug: marketpilot-it
tags:
- Marketing
- Artificial Intelligence
- E-Commerce
- Small Business
- South Korea
website: https://marketpilot.it/
---
