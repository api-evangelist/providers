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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Gemnote Agentic Access
  operation_count: 7
  slug: gemnote-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.gemnote.com
  baseurl_source: declared
  description: The catalog of gifts available to send.
  name: Gemnote Gifts API
  slug: gemnote-gifts-api
- baseURL: https://api.gemnote.com
  baseurl_source: declared
  description: The catalog of greeting cards / postcards available to include.
  name: Gemnote Greeting Cards API
  slug: gemnote-greeting-cards-api
- baseURL: https://api.gemnote.com
  baseurl_source: declared
  description: Orders that send a gift and optional greeting card to a recipient.
  name: Gemnote Shipments API
  slug: gemnote-shipments-api
artifact_total: 11
collections:
- collection_type: open
  name: Gemnote Gifts API
  slug: open-gemnote-gifts-api
- collection_type: open
  name: Gemnote Gifts Greeting Cards API
  slug: open-gemnote-greeting-cards-api
- collection_type: open
  name: Gemnote Gifts Shipments API
  slug: open-gemnote-shipments-api
common:
- group: agent
  href: https://artifacts.apis.io/gemnote/skills/gemnote-send-a-gift.md
  title: ''
  type: AgentSkill
  url: skills/gemnote-send-a-gift.md
- group: agent
  href: https://artifacts.apis.io/gemnote/mcp/gemnote-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gemnote-mcp.yml
- group: other
  href: https://artifacts.apis.io/gemnote/overlays/gemnote-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gemnote-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.gemnote.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://github.com/gemnote/api
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/gemnote/api
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/gemnote/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gemnote
- group: company
  title: ''
  type: Blog
  url: https://www.gemnote.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gemnote.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gemnote.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.gemnote.com/hc/en-us
- group: agent
  href: https://artifacts.apis.io/gemnote/llms/gemnote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gemnote-llms.txt
- group: agent
  href: https://artifacts.apis.io/gemnote/well-known/gemnote-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gemnote-well-known.yml
- group: auth
  href: https://artifacts.apis.io/gemnote/security/gemnote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gemnote-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/gemnote/terms/gemnote-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gemnote-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gemnote/eligibility/gemnote-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gemnote-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gemnote/ai-preferences/gemnote-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gemnote-ai-preferences.yml
created: '2026-07-17'
description: Gemnote is a corporate gifting and swag management platform that helps businesses design, produce, warehouse, and ship custom branded merchandise and gifts worldwide. Founded in 2014 and based in Union City, California, and backed by Y Combinator, Gemnote pairs a swag management app (inventory, order tracking, e-commerce swag stores, and Shopify integration) with human design and fulfillment expertise, and is used by companies such as Reddit, Google, Airbnb, and Sephora for employee swag, new-hire kits, PR and influencer kits, event giveaways, and packaging. Gemnote also publishes a JSON:API-style REST API that lets partners list gifts and greeting cards, create shipments to recipients, and track fulfillment programmatically, with a sandbox environment for testing.
image: https://www.gemnote.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Gemnote
nav: Providers
network: true
overview: 'Gemnote publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Gifts API, Greeting Cards API, and Shipments API. Tagged areas include Company, Corporate Gifting, Swag Management, Branded Merchandise, and Fulfillment.


  The Gemnote catalog on APIs.io includes 1 Spectral governance ruleset.


  Gemnote''s developer surface includes documentation, API reference, engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Gemnote API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: gemnote-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.54
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 16.5
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gemnote/gemnote-2026-07-25T215530.png
security:
- kind: authentication
  name: Gemnote Authentication
  slug: gemnote-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gemnote Domain Security
  slug: gemnote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Send a gift with Gemnote
  slug: gemnote-send-a-gift
  url: https://artifacts.apis.io/gemnote/skills/gemnote-send-a-gift.md
slug: gemnote
tags:
- Company
- Corporate Gifting
- Swag Management
- Branded Merchandise
- Fulfillment
- E-Commerce
- Shipping
- Y Combinator
website: https://www.gemnote.com/
---
