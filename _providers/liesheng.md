---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Suunto Cloud API (also called the Integration API) gives approved partners OAuth2-authorized access to a Suunto App user's workout and daily-activity data. Workouts are delivered as FIT files carr
  name: Suunto Cloud API
  slug: suunto-cloud-api
- description: The HAYLOU brand storefront exposes an agent-facing commerce surface over the Universal Commerce Protocol, reachable as a live MCP endpoint. Agents can search the catalog, build a cart, create and upd
  name: HAYLOU Commerce (UCP/MCP)
  slug: haylou-ucp
artifact_total: 7
asyncapis:
- description: ''
  name: Liesheng Suunto Webhooks
  slug: liesheng-suunto-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/liesheng/lifecycle/liesheng-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/liesheng-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/liesheng/hosts/liesheng-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liesheng-hosts.yml
- group: other
  href: https://artifacts.apis.io/liesheng/vendors/liesheng-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liesheng-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://liesheng.cc
- group: company
  title: ''
  type: About
  url: https://liesheng.cc/about.html
- group: other
  title: ''
  type: ProductCatalog
  url: https://liesheng.cc/product.html
- group: operate
  title: ''
  type: Support
  url: https://liesheng.cc/support.html
- group: operate
  title: ''
  type: Community
  url: https://liesheng.cc/forum.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liesheng.cc/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liesheng.cc/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apizone.suunto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apizone.suunto.com/how-to-start
- group: docs
  title: ''
  type: APIReference
  url: https://apizone.suunto.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://apizone.suunto.com/how-to-start
- group: start
  title: ''
  type: SignUp
  url: https://www.suunto.com/welcomepartners
- group: auth
  href: https://artifacts.apis.io/liesheng/authentication/liesheng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liesheng-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liesheng/scopes/liesheng-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/liesheng-scopes.yml
- group: design
  href: https://artifacts.apis.io/liesheng/asyncapi/liesheng-suunto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/liesheng-suunto-webhooks.yml
- group: design
  href: https://artifacts.apis.io/liesheng/conventions/liesheng-conventions.yml
  title: ''
  type: Conventions
  url: conventions/liesheng-conventions.yml
- group: start
  href: https://artifacts.apis.io/liesheng/sandbox/liesheng-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/liesheng-sandbox.yml
- group: design
  href: https://artifacts.apis.io/liesheng/lifecycle/liesheng-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/liesheng-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/liesheng/conformance/liesheng-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liesheng-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liesheng/well-known/liesheng-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liesheng-well-known.yml
- group: build
  href: https://artifacts.apis.io/liesheng/packages/liesheng-packages.yml
  title: ''
  type: Packages
  url: packages/liesheng-packages.yml
- group: agent
  href: https://artifacts.apis.io/liesheng/llms/liesheng-haylou-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liesheng-haylou-llms.txt
- group: agent
  href: https://artifacts.apis.io/liesheng/mcp/liesheng-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/liesheng-mcp.yml
- group: auth
  href: https://artifacts.apis.io/liesheng/security/liesheng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liesheng-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/liesheng/terms/liesheng-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liesheng-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liesheng/privacy/liesheng-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liesheng-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liesheng/eligibility/liesheng-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liesheng-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/liesheng/ai-preferences/liesheng-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/liesheng-ai-preferences.yml
created: '2026-07-17'
description: Liesheng Group (猎声集团 / Liesheng Technology) is a Dongguan, Guangdong based consumer-electronics company founded on 25 May 2015 as one of Xiaomi's first ecosystem-chain suppliers. It operates as a global ODM/OEM solution provider — it engineered the Redmi AirDots true-wireless earbuds — while building its own brand portfolio, and reaches customers in more than 100 countries and regions. Liesheng launched the HAYLOU brand of wireless audio, smart wearables, bone- conduction headphones and microphones in 2017, and in 2022 acquired SUUNTO, the 85-year-old Finnish premium sports-watch and outdoor-instrument brand, in the same year it raised a B round led by Cathay Capital and a B+ round led by Amer Sports. Liesheng publishes no corporate API of its own; its developer surface is the Suunto Cloud API (Integration API), a partner-gated OAuth2 workout and daily-activity data API served through the Suunto API Zone.
image: https://liesheng.cc/phone/images/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at haylou.com over HTTP; 5 tools listed.
  name: Liesheng Group MCP Server
  slug: haylou-ucp
modified: '2026-07-19'
name: Liesheng Group
nav: Providers
network: true
overview: 'Liesheng Group is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Wearables, Audio, and Sports.


  The Liesheng Group catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Liesheng Group''s developer surface includes support, documentation, API reference, getting-started guide, signup flow, authentication, sandbox, and 24 more developer resources.'
random_paper: 7
scopes:
- name: Liesheng Group Scopes
  scope_count: 1
  slug: liesheng-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 12.1
      score: 22.5
      weight: 0.15
    base: 42.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.27
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 44.3
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liesheng/liesheng-2026-07-25T225031.png
security:
- kind: authentication
  name: Liesheng Group Authentication
  slug: liesheng-authentication
  summary_line: oauth2/apiKey/http · 3 schemes
- kind: domain-security
  name: Liesheng Group Domain Security
  slug: liesheng-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liesheng
tags:
- Company
- Consumer Electronics
- Wearables
- Audio
- Sports
- Fitness
- Health
- IoT
- ODM
- OEM
- China
website: https://liesheng.cc
---
