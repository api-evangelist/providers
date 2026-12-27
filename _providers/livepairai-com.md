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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Agent API from LivePair AI — 13 operation(s) for agent.
  name: LivePair AI Agent API
  slug: livepairai-com-agent-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/livepairai-com/capabilities/livepairai-com-capability-edges.yml
  title: LivePair AI Business Capability Map
  type: CapabilityMap
  url: capabilities/livepairai-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/livepairai-com/cli/livepairai-com-cli.yml
  title: ''
  type: CLI
  url: cli/livepairai-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://livepairai.com/security
- group: auth
  href: https://artifacts.apis.io/livepairai-com/authentication/livepairai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livepairai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/livepairai-com/errors/livepairai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livepairai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/livepairai-com/conformance/livepairai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livepairai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livepairai-com/llms/livepairai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livepairai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/livepairai-com/mcp/livepairai-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livepairai-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/livepairai-com/well-known/livepairai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livepairai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/livepairai-com/well-known/livepairai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livepairai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/livepairai-com/hosts/livepairai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livepairai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/livepairai-com/vendors/livepairai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livepairai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/livepairai-com/packages/livepairai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/livepairai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/livepairai-com/packages/livepairai-com-packages.yml
  title: ''
  type: Packages
  url: packages/livepairai-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livepairai.com/terms
- group: operate
  title: ''
  type: Support
  url: https://livepairai.com/support
- group: auth
  title: ''
  type: Security
  url: https://livepairai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livepairai.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://livepairai.com/news
- group: start
  title: ''
  type: Login
  url: https://livepairai.com/auth/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://livepairai.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://livepairai.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://livepairai.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://livepairai.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://livepairai.com/docs/api
- group: auth
  href: https://artifacts.apis.io/livepairai-com/security/livepairai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/livepairai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/livepairai-com/security/livepairai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livepairai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livepairai-com/security/livepairai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livepairai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livepairai.com/
created: '2026-11-17'
description: LivePair AI provides a private AI image and video generation studio, offering tools and APIs for creating images, videos, and edits using frontier models like Qwen, Seedream, and Wan. Users can generate content via a web interface or programmatically through an OpenAI‑compatible API, with pay‑per‑result pricing and automatic deletion of assets after 48 hours. The platform integrates with ComfyUI, supports model selection, and includes community features such as a gallery and creator earnings.
image: https://livepairai.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at livepairai.com.
  name: LivePair AI MCP Server
  slug: livepairai-com-mcp-yml
modified: '2026-11-17'
name: LivePair AI
nav: Providers
network: true
overview: 'LivePair AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Private API, and Community.


  LivePair AI''s developer surface includes CLI, authentication, support, documentation, changelog, engineering blog, getting-started guide, and 22 more developer resources.'
random_paper: 26
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.5
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 62.8
    discoverability: 78.3
    operational_transparency: 23.8
  previous_composite: 47.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livepairai-com/livepairai-com-2026-12-08T225007.png
security:
- kind: authentication
  name: LivePair AI Authentication
  slug: livepairai-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LivePair AI Domain Security
  slug: livepairai-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: LivePair AI Vulnerability Disclosure
  slug: livepairai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: LivePair AI Trust Center
  slug: livepairai-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: livepairai-com
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Private API
- Community
website: https://livepairai.com/
---
