---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: High‑precision astrological calculations, ephemeris, transit horoscopes and Vedic charts via a REST API.
  name: ERUX Astrology API
  slug: erux-astrology-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://erux.ai/privacy
- group: design
  href: https://artifacts.apis.io/erux-ai/conformance/erux-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/erux-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/erux-ai/llms/erux-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erux-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/erux-ai/mcp/erux-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/erux-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/erux-ai/well-known/erux-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/erux-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/erux-ai/well-known/erux-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/erux-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/erux-ai/well-known/erux-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/erux-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/erux-ai/hosts/erux-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/erux-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/erux-ai/vendors/erux-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/erux-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://erux.ai/login
- group: auth
  href: https://artifacts.apis.io/erux-ai/security/erux-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/erux-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/erux-ai/security/erux-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erux-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erux.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://erux.ai/developers/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://erux.ai/developers/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://erux.ai/developers/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://erux.ai/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://erux.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://erux.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://erux.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://erux.ai/privacy-policy
created: '2026-11-07'
description: ERUX provides high-precision astrological birth chart calculations combined with AI-driven psychological insights. The platform merges Western tropical and Vedic sidereal astrology, offering detailed personal, career, and relationship analyses. It also supports mundane astrology for entities like nations and companies, delivering data-backed interpretations and remedial recommendations. ERUX aims to bridge ancient wisdom with modern computational intelligence for self-discovery and educational exploration.
image: https://erux.ai/images/og-main.png?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at api.erux.ai.
  name: ERUX MCP Server
  slug: erux-ai-mcp-yml
modified: '2026-11-07'
name: ERUX
nav: Providers
network: true
overview: 'ERUX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Artificial Intelligence, Personal Development, Data Science, and Platform.


  ERUX''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 16 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 24.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ERUX Domain Security
  slug: erux-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ERUX Vulnerability Disclosure
  slug: erux-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: erux-ai
tags:
- Astrology
- Artificial Intelligence
- Personal Development
- Data Science
- Platform
website: https://erux.ai/
---
