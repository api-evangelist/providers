---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
  score: 19.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ClientProof Agentic Access
  operation_count: 3
  slug: useclientproof-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Minimal read‑only API for client testimonial widget platform (read‑only agent tools). See OpenAPI spec.
  name: ClientProof Agent API
  slug: clientproof-agent-api
artifact_total: 8
common:
- group: docs
  title: ''
  type: APIReference
  url: https://useclientproof.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/useclientproof-com/agentic-access/useclientproof-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/useclientproof-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/useclientproof-com/plans/useclientproof-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/useclientproof-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/useclientproof-com/rules/useclientproof-com-rules.yml
  title: ''
  type: Spectral
  url: rules/useclientproof-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/useclientproof-com/changelog/useclientproof-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/useclientproof-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/useclientproof-com/errors/useclientproof-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useclientproof-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useclientproof-com/conformance/useclientproof-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useclientproof-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useclientproof-com/llms/useclientproof-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useclientproof-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/useclientproof-com/mcp/useclientproof-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/useclientproof-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/useclientproof-com/well-known/useclientproof-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useclientproof-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/useclientproof-com/hosts/useclientproof-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useclientproof-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/useclientproof-com/vendors/useclientproof-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useclientproof-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://useclientproof.com/help
- group: auth
  title: ''
  type: Security
  url: https://useclientproof.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://useclientproof.com/news
- group: start
  title: ''
  type: Login
  url: https://useclientproof.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://useclientproof.com/changelog
- group: auth
  href: https://artifacts.apis.io/useclientproof-com/authentication/useclientproof-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useclientproof-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/useclientproof-com/security/useclientproof-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/useclientproof-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/useclientproof-com/security/useclientproof-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useclientproof-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useclientproof.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://useclientproof.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useclientproof.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useclientproof.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://useclientproof.com/openapi.json
  - status: 401
    url: https://useclientproof.com/api/mcp
  - status: 200
    url: https://useclientproof.com/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: ClientProof provides a testimonial widget platform that helps agencies and businesses collect, moderate, and display client testimonials across websites. It offers a free plan for small teams and a paid plan with unlimited workspaces, enabling users to create collection links, approval queues, and customizable Wall of Love displays. The service includes pricing calculators, ROI tools, and integrates with marketing stacks, aiming to streamline social proof management for agencies managing multiple client rosters.
layout: provider
mcp_servers:
- description: Remote MCP server at useclientproof.com requiring an API key.
  name: ClientProof MCP Server
  slug: useclientproof-com-mcp-yml
modified: '2026-11-27'
name: ClientProof
nav: Providers
network: true
overview: 'ClientProof is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Testimonials, Marketing, Agency Tools, and Client Management.


  The ClientProof catalog on APIs.io includes 1 Spectral governance ruleset.


  ClientProof''s developer surface includes API reference, changelog, support, authentication, pricing, and 19 more developer resources.'
plans:
- name: ClientProof Plans Pricing
  plan_count: 2
  slug: useclientproof-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: ClientProof API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: useclientproof-com-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 27.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClientProof Authentication
  slug: useclientproof-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ClientProof Domain Security
  slug: useclientproof-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ClientProof Vulnerability Disclosure
  slug: useclientproof-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: useclientproof-com
tags:
- Software-as-a-Service
- Testimonials
- Marketing
- Agency Tools
- Client Management
- Web Widgets
website: https://useclientproof.com/
---
