---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agentic_commerce: platform
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Rokid Glass3 / Sprite Enterprise cloud API. Device registration lookup and real-time telemetry, message push to glasses, paged AI agent chat logs, RTC remote-collaboration meeting history and part
  name: Rokid Sprite Enterprise OpenAPI
  slug: rokid-sprite-enterprise-openapi
- description: Rokid's global storefront implements the Universal Commerce Protocol for agent-driven commerce, with a UCP merchant profile at /.well-known/ucp and a live MCP endpoint exposing catalog search, cart, c
  name: Rokid Store Agent Commerce API
  slug: rokid-store-agent-commerce-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/rokid/security/rokid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rokid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rokid.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.rokid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://x-docs.rokid.com/docs/en/
- group: docs
  title: ''
  type: APIReference
  url: https://x-docs.rokid.com/docs/en/openapi/ApiKey.html
- group: start
  title: ''
  type: GettingStarted
  url: https://x-docs.rokid.com/docs/en/terminal-sdk/getting-started/%E5%BF%AB%E9%80%9F%E5%BC%80%E5%A7%8B.html
- group: operate
  title: ''
  type: Support
  url: https://forum.rokid.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://global.rokid.com/pages/support
- group: company
  title: ''
  type: Blog
  url: https://global.rokid.com/blogs/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rokid
- group: start
  title: ''
  type: Login
  url: https://global.rokid.com/account/login
- group: commercial
  title: ''
  type: Pricing
  url: https://global.rokid.com/collections/all
- group: commercial
  title: ''
  type: TermsOfService
  url: https://global.rokid.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://global.rokid.com/policies/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rokid/authentication/rokid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rokid-authentication.yml
- group: design
  href: https://artifacts.apis.io/rokid/errors/rokid-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/rokid-error-codes.yml
- group: design
  href: https://artifacts.apis.io/rokid/conventions/rokid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rokid-conventions.yml
- group: design
  href: https://artifacts.apis.io/rokid/data-model/rokid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rokid-data-model.yml
- group: design
  href: https://artifacts.apis.io/rokid/lifecycle/rokid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rokid-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rokid/changelog/rokid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rokid-changelog.yml
- group: design
  href: https://artifacts.apis.io/rokid/conformance/rokid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rokid-conformance.yml
- group: build
  href: https://artifacts.apis.io/rokid/packages/rokid-packages.yml
  title: ''
  type: Packages
  url: packages/rokid-packages.yml
- group: build
  href: https://artifacts.apis.io/rokid/packages/rokid-packages.yml
  title: ''
  type: SDKs
  url: packages/rokid-packages.yml
- group: build
  href: https://artifacts.apis.io/rokid/cli/rokid-cli.yml
  title: ''
  type: CLI
  url: cli/rokid-cli.yml
- group: other
  href: https://artifacts.apis.io/rokid/grpc/rokid-protobuf.yml
  title: ''
  type: Protobuf
  url: grpc/rokid-protobuf.yml
- group: agent
  href: https://artifacts.apis.io/rokid/well-known/rokid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rokid-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rokid/llms/rokid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rokid-llms.txt
- group: agent
  href: https://artifacts.apis.io/rokid/mcp/rokid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rokid-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rokid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rokid/terms/rokid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rokid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rokid/privacy/rokid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rokid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rokid/eligibility/rokid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rokid-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rokid/data-license/rokid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rokid-data-license.yml
created: '2026-08-05'
description: Rokid is a Chinese AR and AI wearables company that designs smart glasses and the operating system that runs on them. Its consumer line spans Rokid Glasses, Rokid AI Glasses Style, Rokid AR Spatial and Rokid Max 2, and its enterprise line is Rokid Glass3 / Sprite, backed by the YodaOS and YodaOS-Sprite operating systems. Rokid exposes three distinct developer surfaces. The Sprite Enterprise cloud OpenAPI at api.rokid.com covers device management, message push to glasses, AI agent chat logs, RTC remote-collaboration meeting history and AI work-assistant task records, authenticated with a bearer API key issued by sales. Terminal SDKs for the glasses and the companion phone are distributed from Rokid's own Maven repository at maven.rokid.com, with a dated release changelog and a provider-published Agent Skill package for AI coding tools. Separately, the global storefront implements the Universal Commerce Protocol with a live MCP endpoint, an llms.txt and an agents.md for buying
  agents.
image: https://static.rokidcdn.com/web_assets/site/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at global.rokid.com.
  name: Rokid MCP Server
  slug: rokid-mcp-yml
modified: '2026-08-05'
name: Rokid
nav: Providers
network: true
overview: 'Rokid is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Smart Glasses, Augmented Reality, Wearables, Artificial Intelligence, and Spatial Computing.


  Rokid''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 26 more developer resources.'
random_paper: 17
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 44.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.56
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 45.6
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rokid/rokid-2026-09-02T154100.png
security:
- kind: authentication
  name: Rokid Authentication
  slug: rokid-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Rokid Domain Security
  slug: rokid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: rokid-glass3-sdk
  slug: rokid-glass3-sdk
  url: https://artifacts.apis.io/rokid/skills/rokid-glass3-sdk.md
slug: rokid
tags:
- Smart Glasses
- Augmented Reality
- Wearables
- Artificial Intelligence
- Spatial Computing
- Device Management
- Consumer Electronics
- Voice
- Enterprise
- Hardware
- Agents
website: https://www.rokid.com/
---
