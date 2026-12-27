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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP (Machine-Callable Protocol) API for GetCited providing SEO automation operations.
  name: GetCited MCP API
  slug: getcited-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getcited-dev/well-known/getcited-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcited-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcited-dev/hosts/getcited-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcited-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcited-dev/vendors/getcited-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcited-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcited.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://getcited.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcited.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://getcited.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://getcited.dev/docs/mcp
- group: auth
  href: https://artifacts.apis.io/getcited-dev/security/getcited-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcited-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcited.dev/
- group: company
  title: ''
  type: Blog
  url: https://getcited.dev/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getcited.dev/.well-known/agent-skills/index.json
created: '2026-11-09'
description: GetCited provides SEO automation and answer engine optimization, allowing users to connect a coding agent to audit and fix site SEO and AI visibility with a single prompt. The platform offers features like automated audits, fixes integrated into code repositories, and measurable results, targeting developers and teams seeking to improve search engine rankings and AI-driven content visibility.
layout: provider
modified: '2026-11-09'
name: GetCited
nav: Providers
network: true
overview: 'GetCited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Automation, Artificial Intelligence, and Developer Tools.


  GetCited''s developer surface includes support, documentation, engineering blog, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getcited-dev/getcited-dev-2026-12-08T212018.png
security:
- kind: domain-security
  name: GetCited Domain Security
  slug: getcited-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: getcited-dev
tags:
- Company
- SEO
- Automation
- Artificial Intelligence
- Developer Tools
website: https://getcited.dev/
---
