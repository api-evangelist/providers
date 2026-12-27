---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server exposing the Deeplead API as tools to Claude, ChatGPT, Cursor and other agents. Sign in with OAuth (dynamic client registration supported) or pass an API key as a '
  name: Deeplead MCP Server
  slug: deeplead-mcp-server
- baseURL: https://www.deeplead.io/api/v1
  baseurl_source: declared
  description: The Account API from Deeplead — 1 operation(s) for account.
  name: Deeplead Account API
  slug: deeplead-account-api
- baseURL: https://www.deeplead.io/api/v1
  baseurl_source: declared
  description: The Businesses API from Deeplead — 1 operation(s) for businesses.
  name: Deeplead Businesses API
  slug: deeplead-businesses-api
- baseURL: https://www.deeplead.io/api/v1
  baseurl_source: declared
  description: The Contacts API from Deeplead — 1 operation(s) for contacts.
  name: Deeplead Contacts API
  slug: deeplead-contacts-api
- baseURL: https://www.deeplead.io/api/v1
  baseurl_source: declared
  description: The Deliverability API from Deeplead — 2 operation(s) for deliverability.
  name: Deeplead Deliverability API
  slug: deeplead-deliverability-api
- baseURL: https://www.deeplead.io/api/v1
  baseurl_source: declared
  description: The Organizations API from Deeplead — 3 operation(s) for organizations.
  name: Deeplead Organizations API
  slug: deeplead-organizations-api
- baseURL: https://www.deeplead.io/api/v1
  baseurl_source: declared
  description: The Persons API from Deeplead — 5 operation(s) for persons.
  name: Deeplead Persons API
  slug: deeplead-persons-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/deeplead/capabilities/deeplead-capability-edges.yml
  title: Deeplead Business Capability Map
  type: CapabilityMap
  url: capabilities/deeplead-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/deeplead/plans/deeplead-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deeplead-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/deeplead/mcp/deeplead-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deeplead-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deeplead/well-known/deeplead-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deeplead-well-known.yml
- group: other
  href: https://artifacts.apis.io/deeplead/hosts/deeplead-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deeplead-hosts.yml
- group: other
  href: https://artifacts.apis.io/deeplead/vendors/deeplead-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deeplead-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.deeplead.io/help
- group: auth
  href: https://artifacts.apis.io/deeplead/security/deeplead-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deeplead-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deeplead.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.deeplead.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.deeplead.io/api/v1/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.deeplead.io/developers
- group: start
  title: ''
  type: SignUp
  url: https://www.deeplead.io/login
- group: other
  title: ''
  type: APICatalog
  url: https://www.deeplead.io/.well-known/api-catalog
- group: agent
  href: https://artifacts.apis.io/deeplead/llms/deeplead-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deeplead-llms.txt
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.deeplead.io/.well-known/security.txt
- group: operate
  title: ''
  type: RateLimits
  url: https://www.deeplead.io/api/v1/docs
- group: company
  title: ''
  type: Blog
  url: https://www.deeplead.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deeplead.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deeplead.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deeplead.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/deeplead/terms/deeplead-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deeplead-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deeplead/privacy/deeplead-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deeplead-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deeplead/eligibility/deeplead-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deeplead-eligibility.yml
created: '2026-09-27'
description: Deeplead finds B2B customers and runs cold email outreach to them. It searches local businesses, companies and people, finds decision makers with verified work emails and phone numbers, and sends personalized campaigns from warmed-up inboxes with one inbox for every reply. The same data is available to developers and AI agents through a REST API with an OpenAPI 3.1 contract and a remote MCP server, both authenticated with an API key or OAuth.
finops:
- has_sources: true
  method: derived
  name: Deeplead Finops
  primary_unit: subscription
  service_category: ''
  slug: deeplead-finops
  template: false
image: https://deeplead.io/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.deeplead.io requiring OAuth.
  name: Deeplead MCP Server
  slug: deeplead-mcp-yml
modified: '2026-09-27'
name: Deeplead
nav: Providers
network: true
overview: 'Deeplead publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Businesses API, Contacts API, and 4 more. Tagged areas include Company, Lead Generation, Cold Email, Artificial Intelligence, and Sales Automation.


  The Deeplead catalog on APIs.io includes 1 Spectral governance ruleset.


  Deeplead''s developer surface includes support, documentation, API reference, getting-started guide, signup flow, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Deeplead Plans Pricing
  plan_count: 2
  slug: deeplead-plans-pricing
- name: Deeplead Price Estimates
  plan_count: 0
  slug: deeplead-price-estimates
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Deeplead API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 1
  slug: deeplead-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.31
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 9.5
  previous_composite: 47.3
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deeplead/deeplead-2026-10-11T103638.png
security:
- kind: domain-security
  name: Deeplead Domain Security
  slug: deeplead-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: deeplead
tags:
- Company
- Lead Generation
- Cold Email
- Artificial Intelligence
- Sales Automation
website: https://www.deeplead.io/
---
