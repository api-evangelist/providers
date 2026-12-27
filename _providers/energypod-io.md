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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EnergyPod Agentic Access
  operation_count: 10
  slug: energypod-io-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Read‑only public API for weekly digests, episodes, search etc.
  name: EnergyPod API
  slug: energypod-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/energypod-io/agentic-access/energypod-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/energypod-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/energypod-io/rate-limits/energypod-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/energypod-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/energypod-io/rules/energypod-io-rules.yml
  title: ''
  type: Spectral
  url: rules/energypod-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/energypod-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/energypod-io/authentication/energypod-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/energypod-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/energypod-io/scopes/energypod-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/energypod-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/energypod-io/lifecycle/energypod-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/energypod-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/energypod-io/errors/energypod-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/energypod-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/energypod-io/conformance/energypod-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/energypod-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/energypod-io/llms/energypod-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energypod-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/energypod-io/mcp/energypod-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/energypod-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/energypod-io/well-known/energypod-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/energypod-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/energypod-io/hosts/energypod-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energypod-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/energypod-io/vendors/energypod-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/energypod-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/energypod-io/security/energypod-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energypod-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://energypod.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://energypod.io/api
- group: docs
  title: ''
  type: Documentation
  url: https://energypod.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://energypod.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://energypod.io/signup
- group: start
  title: ''
  type: SignUp
  url: https://energypod.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://energypod.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://energypod.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/m4rz910
- group: commercial
  href: https://artifacts.apis.io/energypod-io/terms/energypod-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/energypod-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/energypod-io/privacy/energypod-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energypod-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/energypod-io/eligibility/energypod-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/energypod-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/energypod-io/ai-preferences/energypod-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/energypod-io-ai-preferences.yml
created: '2026-11-06'
description: EnergyPod delivers weekly digests of the most relevant energy podcasts, providing AI‑compressed briefings of every episode worth hearing. Users can search editions, episodes, people, and companies, and sign up for email delivery of each new podcast digest. No spam, unsubscribe anytime.
image: https://energypod.io/static/og-energypod.png?v=1792993508
layout: provider
mcp_servers:
- description: Remote MCP server at energypod.io requiring OAuth.
  name: EnergyPod MCP Server
  slug: energypod-io-mcp-yml
modified: '2026-11-06'
name: EnergyPod
nav: Providers
network: true
overview: 'EnergyPod is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Podcasts, Artificial Intelligence, Weekly, and Media.


  The EnergyPod catalog on APIs.io includes 1 Spectral governance ruleset.


  EnergyPod''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, and 23 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 2
  name: EnergyPod Rate Limits
  slug: energypod-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: EnergyPod API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: energypod-io-rules
scopes:
- name: EnergyPod Scopes
  scope_count: 1
  slug: energypod-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.49
      facet: regulatory
      mean: 13.2
      score: 23.1
      weight: 0.15
    base: 33.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.0
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EnergyPod Authentication
  slug: energypod-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: EnergyPod Domain Security
  slug: energypod-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: energypod-io
tags:
- Energy
- Podcasts
- Artificial Intelligence
- Weekly
- Media
website: https://energypod.io/
---
