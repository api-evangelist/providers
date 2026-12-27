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
    agentic_access: derived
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
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SnagRes Agentic Access
  operation_count: 8
  slug: snagres-com-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: Read-only restaurant reservation availability for New York, San Francisco, Los Angeles and Chicago.
  name: SnagRes Public API
  slug: snagres-public-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/snagres-com/agentic-access/snagres-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snagres-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/snagres-com/rules/snagres-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snagres-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/snagres-com/security/snagres-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/snagres-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/snagres-com/conformance/snagres-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snagres-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snagres-com/llms/snagres-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snagres-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/snagres-com/mcp/snagres-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/snagres-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/snagres-com/well-known/snagres-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snagres-com-security.txt
- group: agent
  href: https://artifacts.apis.io/snagres-com/well-known/snagres-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snagres-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/snagres-com/hosts/snagres-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snagres-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snagres-com/vendors/snagres-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snagres-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://snagres.com/status
- group: start
  title: ''
  type: SignUp
  url: https://snagres.com/signup
- group: docs
  title: ''
  type: Documentation
  url: https://snagres.com/guides
- group: auth
  href: https://artifacts.apis.io/snagres-com/security/snagres-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snagres-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snagres-com/security/snagres-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snagres-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snagres.com/
- group: docs
  title: ''
  type: APIReference
  url: https://snagres.com/openapi-public.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snagres.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snagres.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snagres.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snagres.com/privacy
created: '2026-11-24'
description: SnagRes provides a platform that tracks restaurant reservation availability across major US cities including New York, San Francisco, Los Angeles, and Chicago. Users can receive alerts when tables become available, helping them secure dining spots at popular venues. The service aggregates real-time data from restaurant reservation systems and presents it via a public read‑only API for developers to build applications, bots, or personal tools that monitor and notify about open reservations.
image: https://snagres.com/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at snagres.com.
  name: SnagRes MCP Server
  slug: snagres-com-mcp-yml
modified: '2026-11-24'
name: SnagRes
nav: Providers
network: true
overview: 'SnagRes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Reservations, Real-Time, and Alerts.


  The SnagRes catalog on APIs.io includes 1 Spectral governance ruleset.


  SnagRes'' developer surface includes signup flow, documentation, API reference, and 18 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: SnagRes API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: snagres-com-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 20.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SnagRes Domain Security
  slug: snagres-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SnagRes Vulnerability Disclosure
  slug: snagres-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: snagres-com
tags:
- Restaurant
- Reservations
- Real-Time
- Alerts
website: https://snagres.com/
---
