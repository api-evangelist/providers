---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A Model Context Protocol server exposed by the WordPress MCP Adapter running on the sequans.com corporate site. Two MCP endpoints are registered and enumerable anonymously through the WordPress REST r
  name: Sequans Website MCP Server
  slug: sequans-site-mcp
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/sequans/security/sequans-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sequans-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sequans/security/sequans-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sequans-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://sequans.com/
- group: company
  title: ''
  type: Blog
  url: https://sequans.com/sequans-blog/
- group: operate
  title: ''
  type: Support
  url: https://sequans.com/my-sequans/
- group: operate
  title: ''
  type: HelpCenter
  url: https://forum.sequans.com/
- group: start
  title: ''
  type: SignUp
  url: https://signup.sequans.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sequans.com/sequans-privacy-policy/
- group: agent
  href: https://artifacts.apis.io/sequans/well-known/sequans-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sequans-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sequans/mcp/sequans-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sequans-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sequans/authentication/sequans-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sequans-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sequans/scopes/sequans-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sequans-scopes.yml
- group: design
  href: https://artifacts.apis.io/sequans/conventions/sequans-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sequans-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sequans/security/sequans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequans-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sequans/llms/sequans-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sequans-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sequans/plans/sequans-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sequans-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sequans/rate-limits/sequans-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sequans-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sequans/conformance/sequans-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sequans-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sequans/conformance/sequans-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sequans-conformance.yml
- group: operate
  title: ''
  type: Contact
  url: https://sequans.com/contact/
- group: other
  href: https://artifacts.apis.io/sequans/privacy/sequans-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sequans-privacy-policy.yml
created: '2026-08-17'
description: 'Sequans Communications S.A. (NYSE: SQNS) is a fabless semiconductor company founded in 2003 and headquartered in Paris, France, designing and supplying 5G and 4G cellular IoT chips and modules. Its massive-IoT portfolio is built on the Monarch LTE-M/NB-IoT and Calliope Cat 1bis platforms, and its broadband-IoT portfolio on the Cassiopeia Cat 4/Cat 6 and Taurus 5G platforms, alongside the Iris software-defined RF transceiver and licensable silicon and software IP. Sequans sells chips, modules and IP to device makers rather than a developer-facing web API: its technical documentation, firmware, SDKs and AT-command references are distributed through the my.sequans.com support zone and the download.sequans.com customer portal, both of which require an account. The only anonymously reachable machine-readable surfaces on sequans.com are the WordPress REST API behind the corporate site and a WordPress MCP Adapter server advertised through RFC 8414 / RFC 9728 OAuth discovery documents.'
image: https://sequans.com/wp-content/uploads/2025/07/cropped-sequans-logo.png.png
layout: provider
mcp_servers:
- description: Sequans' corporate website (sequans.com, WordPress) runs the WordPress MCP Adapter, which exposes a remote Model Context Protocol server. Sequans does not document or announce it anywhere; it was foun
  name: Sequans MCP Server
  slug: sequans
modified: '2026-09-16'
name: Sequans
nav: Providers
network: true
overview: 'Sequans is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Cellular IoT, 5G, and LTE-M.


  Sequans'' developer surface includes engineering blog, support, signup flow, authentication, and 17 more developer resources.'
plans:
- name: Sequans Plans Pricing
  plan_count: 0
  slug: sequans-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Sequans Rate Limits
  slug: sequans-rate-limits
scopes:
- name: Sequans Scopes
  scope_count: 1
  slug: sequans-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 20.4
      score: 35.2
      weight: 0.15
    base: 18.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 20.5
  provenance:
    conformance: derived
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sequans/sequans-2026-09-02T154933.png
security:
- kind: authentication
  name: Sequans Authentication
  slug: sequans-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Sequans Domain Security
  slug: sequans-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sequans Vulnerability Disclosure
  slug: sequans-vulnerability-disclosure
  summary_line: Hackerone
slug: sequans
tags:
- Company
- Semiconductors
- Cellular IoT
- 5G
- LTE-M
- NB-IoT
- IoT Modules
- Hardware
- Telecommunications
- France
website: https://sequans.com/
---
