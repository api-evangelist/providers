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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Japan Startup Resources Agentic Access
  operation_count: 1
  slug: japanstartupresources-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: API providing curated weekly events and news via MCP JSON-RPC.
  name: Japan Startup Resources API
  slug: japan-startup-resources
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/japanstartupresources-com/agentic-access/japanstartupresources-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/japanstartupresources-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/japanstartupresources-com/rules/japanstartupresources-com-rules.yml
  title: ''
  type: Spectral
  url: rules/japanstartupresources-com-rules.yml
- group: design
  href: https://artifacts.apis.io/japanstartupresources-com/errors/japanstartupresources-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/japanstartupresources-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/japanstartupresources-com/conformance/japanstartupresources-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/japanstartupresources-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/japanstartupresources-com/well-known/japanstartupresources-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/japanstartupresources-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/japanstartupresources-com/hosts/japanstartupresources-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/japanstartupresources-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/japanstartupresources-com/vendors/japanstartupresources-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/japanstartupresources-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://japanstartupresources.com/directory/news
- group: start
  title: ''
  type: Login
  url: https://japanstartupresources.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://japanstartupresources.com/directory/incorporation
- group: auth
  href: https://artifacts.apis.io/japanstartupresources-com/scopes/japanstartupresources-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/japanstartupresources-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/japanstartupresources-com/authentication/japanstartupresources-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/japanstartupresources-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/japanstartupresources-com/security/japanstartupresources-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/japanstartupresources-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://japanstartupresources.com/
- group: company
  title: ''
  type: Blog
  url: https://japanstartupresources.com/blog
- group: company
  title: ''
  type: About
  url: https://japanstartupresources.com/about
- group: other
  title: ''
  type: Directory
  url: https://japanstartupresources.com/directory
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://japanstartupresources.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://japanstartupresources.com/openapi.json
  - status: 401
    url: https://japanstartupresources.com/mcp
  - status: 200
    url: https://japanstartupresources.com/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: Japan Startup Resources is an independent directory and weekly newsletter that helps entrepreneurs start and run businesses in Japan. It curates guides, visa information, incorporation steps, funding sources, accelerators, coworking spaces, job listings, and community resources. The site offers a free newsletter every Friday with new entries and analysis of policy changes, aiming to simplify the fragmented ecosystem for foreign founders.
layout: provider
modified: '2026-11-12'
name: Japan Startup Resources
nav: Providers
network: true
overview: 'Japan Startup Resources is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Startups, Japan, Entrepreneurship, Directory, and Newsletters.


  The Japan Startup Resources catalog on APIs.io includes 1 Spectral governance ruleset.


  Japan Startup Resources'' developer surface includes getting-started guide, authentication, engineering blog, and 15 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Japan Startup Resources API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: japanstartupresources-com-rules
scopes:
- name: Japan Startup Resources Scopes
  scope_count: 1
  slug: japanstartupresources-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/japanstartupresources-com/japanstartupresources-com-2026-12-08T221615.png
security:
- kind: authentication
  name: Japan Startup Resources Authentication
  slug: japanstartupresources-com-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Japan Startup Resources Domain Security
  slug: japanstartupresources-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: japanstartupresources-com
tags:
- Startups
- Japan
- Entrepreneurship
- Directory
- Newsletters
website: https://japanstartupresources.com/
---
