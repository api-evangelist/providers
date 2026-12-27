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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lightbringer Agentic Access
  operation_count: 7
  slug: lightbringer-com-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.lightbringer.com
  baseurl_source: declared
  description: The Oauth API from Lightbringer — 2 operation(s) for oauth.
  name: Lightbringer OAuth API
  slug: lightbringer-com-oauth-api
- baseURL: https://app.lightbringer.com
  baseurl_source: declared
  description: The Public API from Lightbringer — 2 operation(s) for public.
  name: Lightbringer Public API
  slug: lightbringer-com-public-api
- baseURL: https://app.lightbringer.com
  baseurl_source: declared
  description: The .well Known API from Lightbringer — 3 operation(s) for .well known.
  name: Lightbringer .well Known API
  slug: lightbringer-com-well-known-api
artifact_total: 10
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.lightbringer.com/terms
- group: agent
  href: https://artifacts.apis.io/lightbringer-com/agentic-access/lightbringer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightbringer-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lightbringer-com/rules/lightbringer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lightbringer-com-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://lightbringer.com/about/data-security
- group: auth
  href: https://artifacts.apis.io/lightbringer-com/authentication/lightbringer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightbringer-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lightbringer-com/errors/lightbringer-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightbringer-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightbringer-com/conformance/lightbringer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightbringer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lightbringer-com/llms/lightbringer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightbringer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightbringer-com/mcp/lightbringer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightbringer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightbringer-com/well-known/lightbringer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightbringer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightbringer-com/hosts/lightbringer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightbringer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightbringer-com/vendors/lightbringer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightbringer-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://lightbringer.statuspage.io/
- group: company
  title: ''
  type: Newsroom
  url: https://lightbringer.com/press
- group: start
  title: ''
  type: Login
  url: https://app.lightbringer.com/login
- group: other
  title: ''
  type: Leadership
  url: https://lightbringer.com/about/team
- group: auth
  href: https://artifacts.apis.io/lightbringer-com/scopes/lightbringer-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lightbringer-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lightbringer-com/security/lightbringer-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightbringer-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lightbringer-com/security/lightbringer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightbringer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightbringer.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.lightbringer.com/signup
- group: docs
  title: ''
  type: Documentation
  url: https://lightbringer.com/our-platform/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://lightbringer.com/pricing/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://lightbringer.com/api
- group: company
  title: ''
  type: Blog
  url: https://lightbringer.com/lightbringer-learn/blog
- group: operate
  title: ''
  type: Support
  url: https://lightbringer.com/contact/book-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightbringer.com/about/data-security
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lightbringer.com/.well-known/agent-skills/index.json
created: '2026-11-15'
description: Lightbringer provides AI‑powered patent protection services for deep‑tech companies, offering idea capture, AI‑drafted patent applications, and registered practitioner review. The platform supports startups to scale‑ups, covering biotech, robotics, climate tech, hardware and semiconductors, with fixed‑price plans, SOC 2 Type 2 compliance, and data security.
image: https://cdn.prod.website-files.com/689ddb3abd6c2c20491ff199/689ddb3abd6c2c20491ff3fb_header%20image%20(1).webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lightbringer.com requiring OAuth.
  name: Lightbringer MCP Server
  slug: lightbringer-com-mcp-yml
modified: '2026-11-15'
name: Lightbringer
nav: Providers
network: true
overview: 'Lightbringer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: OAuth API, Public API, and .well Known API. Tagged areas include Artificial Intelligence, Patents, Deep Tech, Startups, and Platform.


  The Lightbringer catalog on APIs.io includes 1 Spectral governance ruleset.


  Lightbringer''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, support, and 22 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Lightbringer API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: lightbringer-com-rules
scopes:
- name: Lightbringer Scopes
  scope_count: 31
  slug: lightbringer-com-scopes
  summary_line: 31 scopes · authorizationCode
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.21
  coverage:
    artifact_dirs: 19
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 52.4
    developer_ergonomics: 62.1
    discoverability: 78.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lightbringer-com/lightbringer-com-2026-12-08T224701.png
security:
- kind: authentication
  name: Lightbringer Authentication
  slug: lightbringer-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lightbringer Domain Security
  slug: lightbringer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lightbringer Trust Center
  slug: lightbringer-com-trust-center
  summary_line: SOC 2, GDPR
slug: lightbringer-com
tags:
- Artificial Intelligence
- Patents
- Deep Tech
- Startups
- Platform
website: https://lightbringer.com/
---
