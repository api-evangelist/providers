---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 5
  name: SEBBI.PRO Agentic Access
  operation_count: 18
  slug: sebbi-pro-agentic-access
  summary_line: 18 operations · 17 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://sebbi.pro
  baseurl_source: declared
  description: The X API from SEBBI.PRO — 18 operation(s) for x.
  name: SEBBI.PRO X API
  slug: sebbi-pro-x-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/sebbi-pro/agentic-access/sebbi-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sebbi-pro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sebbi-pro/plans/sebbi-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sebbi-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sebbi-pro/rules/sebbi-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/sebbi-pro-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sebbi.pro/trust
- group: auth
  title: ''
  type: Security
  url: https://sebbi.pro/trust
- group: design
  href: https://artifacts.apis.io/sebbi-pro/errors/sebbi-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sebbi-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sebbi-pro/conformance/sebbi-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sebbi-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sebbi-pro/llms/sebbi-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sebbi-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/sebbi-pro/a2a/sebbi-pro-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sebbi-pro-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sebbi-pro/mcp/sebbi-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sebbi-pro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sebbi-pro/well-known/sebbi-pro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sebbi-pro-security.txt
- group: agent
  href: https://artifacts.apis.io/sebbi-pro/well-known/sebbi-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sebbi-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/sebbi-pro/hosts/sebbi-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sebbi-pro-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sebbi.pro/terms
- group: operate
  title: ''
  type: Support
  url: https://sebbi.pro/x/machine/help
- group: start
  title: ''
  type: SignUp
  url: https://sebbi.pro/x/register/list
- group: start
  title: ''
  type: Sandbox
  url: https://sebbi.pro/console
- group: company
  title: ''
  type: Newsroom
  url: https://sebbi.pro/press
- group: other
  title: ''
  type: Leadership
  url: https://sebbi.pro/app/team
- group: docs
  title: ''
  type: APIReference
  url: https://sebbi.pro/developers
- group: auth
  href: https://artifacts.apis.io/sebbi-pro/authentication/sebbi-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sebbi-pro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sebbi-pro/security/sebbi-pro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sebbi-pro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sebbi-pro/security/sebbi-pro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sebbi-pro-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sebbi-pro/security/sebbi-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sebbi-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sebbi.pro/
created: '2026-11-23'
description: SEBBI.PRO provides a proof layer for AI, sealing every AI decision with cryptographic evidence. The platform offers tools for AI oversight, bias testing, compliance, and post‑quantum enforcement, enabling developers and enterprises to audit and verify AI outputs. It includes features such as AI Witness, Trust Centre, and a suite of AI safety utilities, all accessible via a web interface and API key.
image: https://sebbi.pro/og-cover.png
layout: provider
mcp_servers:
- description: Remote MCP server at sebbi.pro.
  name: SEBBI.PRO MCP Server
  slug: sebbi-pro-mcp-yml
modified: '2026-11-23'
name: SEBBI.PRO
nav: Providers
network: true
overview: 'SEBBI.PRO publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: X API. Tagged areas include Artificial Intelligence, Security, Compliance, Blockchain, and Platform.


  The SEBBI.PRO catalog on APIs.io includes 1 Spectral governance ruleset.


  SEBBI.PRO''s developer surface includes support, signup flow, sandbox, API reference, authentication, and 20 more developer resources.'
plans:
- name: SEBBI.PRO Plans Pricing
  plan_count: 1
  slug: sebbi-pro-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: SEBBI.PRO API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: sebbi-pro-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.74
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 30.2
    discoverability: 88.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SEBBI.PRO Authentication
  slug: sebbi-pro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SEBBI.PRO Domain Security
  slug: sebbi-pro-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: SEBBI.PRO Vulnerability Disclosure
  slug: sebbi-pro-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SEBBI.PRO Trust Center
  slug: sebbi-pro-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
slug: sebbi-pro
tags:
- Artificial Intelligence
- Security
- Compliance
- Blockchain
- Platform
website: https://sebbi.pro/
---
