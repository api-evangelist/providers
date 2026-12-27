---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: partial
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
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Book It lets people find local home-service and trade businesses inside Claude and ChatGPT, see the services and price ranges those businesses set themselves, check the windows they take work, and sen
  name: Book It
  slug: book-it
- description: Owner's Desk is a remote MCP server over Streamable HTTP with its own OAuth 2.1 authorization server.
  name: Owner's Desk
  slug: owner-s-desk
- description: AI Front Door provides each business a connector inside Claude and ChatGPT, offering tools to query services, availability, and request bookings.
  name: AI Front Door
  slug: ai-front-door
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/modernmustardseed-com/authentication/modernmustardseed-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modernmustardseed-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/modernmustardseed-com/llms/modernmustardseed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modernmustardseed-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/modernmustardseed-com/mcp/modernmustardseed-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modernmustardseed-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/modernmustardseed-com/well-known/modernmustardseed-com-frontdoor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modernmustardseed-com-frontdoor-security.txt
- group: auth
  href: https://artifacts.apis.io/modernmustardseed-com/well-known/modernmustardseed-com-desk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modernmustardseed-com-desk-security.txt
- group: auth
  href: https://artifacts.apis.io/modernmustardseed-com/well-known/modernmustardseed-com-book-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modernmustardseed-com-book-security.txt
- group: agent
  href: https://artifacts.apis.io/modernmustardseed-com/well-known/modernmustardseed-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modernmustardseed-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/modernmustardseed-com/hosts/modernmustardseed-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/modernmustardseed-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/modernmustardseed-com/vendors/modernmustardseed-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/modernmustardseed-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ModernMustardSeed
- group: auth
  href: https://artifacts.apis.io/modernmustardseed-com/security/modernmustardseed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modernmustardseed-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://modernmustardseed.com/
- group: company
  title: ''
  type: Blog
  url: https://modernmustardseed.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://modernmustardseed.com/about
- group: operate
  title: ''
  type: Support
  url: https://modernmustardseed.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modernmustardseed.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modernmustardseed.com/privacy
- group: commercial
  href: https://artifacts.apis.io/modernmustardseed-com/terms/modernmustardseed-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modernmustardseed-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modernmustardseed-com/privacy/modernmustardseed-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modernmustardseed-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/modernmustardseed/local-growth-crew
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract found; only human‑readable documentation pages.
  evidence:
  - status: 200
    url: https://book.modernmustardseed.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Modern Mustard Seed is an AI product studio in Kalispell, Montana that designs and builds websites, AI voice agents, AI agents, custom software and Claude connectors for businesses across the United States, and manages them end‑to‑end. It offers AI‑driven web experiences, voice receptionists, and software solutions for enterprises, emphasizing integration with large language models and marketing automation.
image: https://modernmustardseed.com/brand/mms-share-flathead-20261025.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at book.modernmustardseed.com.
  name: modernmustardseed-com MCP Server
  slug: modernmustardseed-com-mcp-yml
modified: '2026-10-29'
name: modernmustardseed-com
nav: Providers
network: true
overview: 'modernmustardseed-com is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Studio, Web Development, Voice Agents, and Software.


  modernmustardseed-com''s developer surface includes authentication, engineering blog, documentation, support, and 16 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 17.9
      score: 20.3
      weight: 0.15
    base: 22.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.16
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 90.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modernmustardseed-com/modernmustardseed-com-2026-11-03T135749.png
security:
- kind: authentication
  name: modernmustardseed-com Authentication
  slug: modernmustardseed-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: modernmustardseed-com Domain Security
  slug: modernmustardseed-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: modernmustardseed-com
tags:
- Artificial Intelligence
- Studio
- Web Development
- Voice Agents
- Software
website: https://modernmustardseed.com/
---
