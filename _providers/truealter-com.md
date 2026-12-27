---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ~Alter Agentic Access
  operation_count: 2
  slug: truealter-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Identity infrastructure API
  name: ~Alter API
  slug: alter-api
artifact_total: 9
asyncapis:
- description: ''
  name: Truealter Com Webhooks
  slug: truealter-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/truealter-com/agentic-access/truealter-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/truealter-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/truealter-com/rate-limits/truealter-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truealter-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/truealter-com/rules/truealter-com-rules.yml
  title: ''
  type: Spectral
  url: rules/truealter-com-rules.yml
- group: design
  href: https://artifacts.apis.io/truealter-com/vocabulary/truealter-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truealter-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/truealter-com/asyncapi/truealter-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/truealter-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/truealter-com/conventions/truealter-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/truealter-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/truealter-com/authentication/truealter-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/truealter-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/truealter-com/lifecycle/truealter-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/truealter-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truealter-com/lifecycle/truealter-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truealter-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/truealter-com/conformance/truealter-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truealter-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truealter-com/llms/truealter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truealter-com-llms.txt
- group: other
  href: https://artifacts.apis.io/truealter-com/a2a/truealter-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/truealter-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/truealter-com/mcp/truealter-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/truealter-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/truealter-com/well-known/truealter-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truealter-com-security.txt
- group: auth
  href: https://artifacts.apis.io/truealter-com/well-known/truealter-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truealter-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/truealter-com/well-known/truealter-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truealter-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/truealter-com/well-known/truealter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truealter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/truealter-com/hosts/truealter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truealter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/truealter-com/vendors/truealter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/truealter-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truealter.com/terms
- group: auth
  title: ''
  type: Security
  url: https://truealter.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truealter.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://truealter.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://truealter.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://truealter.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/truealter-com/security/truealter-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truealter-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truealter-com/security/truealter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truealter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truealter.com/
created: '2026-11-27'
description: 'truealter-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://truealter.com/api/og?type=brand&v=3
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.truealter.com.
  name: ~Alter MCP Server
  slug: truealter-com-mcp-yml
modified: '2026-11-27'
name: ~Alter
nav: Providers
network: true
overview: '~Alter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The ~Alter catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ~Alter''s developer surface includes authentication, pricing, documentation, getting-started guide, and 24 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 4
  name: ~Alter Rate Limits
  slug: truealter-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ~Alter API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: truealter-com-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 37.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 52.4
  previous_composite: 40.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ~Alter Authentication
  slug: truealter-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ~Alter Domain Security
  slug: truealter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ~Alter Vulnerability Disclosure
  slug: truealter-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: truealter-com
tags:
- Company
website: https://truealter.com/
---
