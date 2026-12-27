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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: full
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vurto Agentic Access
  operation_count: 1
  slug: vurto-cc-agentic-access
  summary_line: 1 operation
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/vurto-cc/agentic-access/vurto-cc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vurto-cc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vurto-cc/rules/vurto-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/vurto-cc-rules.yml
- group: agent
  href: https://artifacts.apis.io/vurto-cc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/vurto-cc/cli/vurto-cc-cli.yml
  title: ''
  type: CLI
  url: cli/vurto-cc-cli.yml
- group: auth
  href: https://artifacts.apis.io/vurto-cc/security/vurto-cc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vurto-cc-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vurto-cc/conformance/vurto-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vurto-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vurto-cc/mcp/vurto-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vurto-cc-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vurto-cc/well-known/vurto-cc-swap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vurto-cc-swap-security.txt
- group: auth
  href: https://artifacts.apis.io/vurto-cc/well-known/vurto-cc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vurto-cc-security.txt
- group: auth
  href: https://artifacts.apis.io/vurto-cc/well-known/vurto-cc-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vurto-cc-app-security.txt
- group: agent
  href: https://artifacts.apis.io/vurto-cc/well-known/vurto-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vurto-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/vurto-cc/hosts/vurto-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vurto-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/vurto-cc/vendors/vurto-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vurto-cc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vurto-cc/security/vurto-cc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vurto-cc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vurto-cc/security/vurto-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vurto-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vurto.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vurto.cc/
- group: docs
  title: ''
  type: APIReference
  url: https://swap.vurto.cc/openapi.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://swap.vurto.cc/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vurto.cc/developers
- group: operate
  title: ''
  type: Support
  url: https://docs.vurto.cc/faq
- group: company
  title: ''
  type: Blog
  url: https://x.com/VurtoSwap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terms.vurto.cc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.vurto.cc/
created: '2026-11-28'
description: Vurto provides a suite of non‑custodial DeFi applications that enable users to get paid, send payments, swap tokens, and lend on Aave across multiple EVM networks and Solana. All actions are signed in the user’s own wallet, ensuring Vurto never holds custody of funds. The platform offers AI‑assisted tools, transparent fee structures, and extensive network support, aiming for lower fees and secure, permission‑less financial interactions.
image: https://vurto.cc/vurto/vurto-og-1200.png
layout: provider
mcp_servers:
- description: Remote MCP server at ana.vurto.cc.
  name: Vurto MCP Server
  slug: vurto-cc-mcp-yml
modified: '2026-11-28'
name: Vurto
nav: Providers
network: true
overview: 'Vurto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Payments, Swap, and Lending.


  The Vurto catalog on APIs.io includes 1 Spectral governance ruleset.


  Vurto''s developer surface includes CLI, documentation, API reference, getting-started guide, support, engineering blog, and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Vurto API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: vurto-cc-rules
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 19.5
      score: 17.5
      weight: 0.15
    base: 18.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 31.5
    catalog_earned_first_party: 0.0
    catalog_gap: 83.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 51.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vurto Domain Security
  slug: vurto-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vurto Vulnerability Disclosure
  slug: vurto-cc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vurto-cc
tags:
- Company
- DeFi
- Payments
- Swap
- Lending
website: https://vurto.cc/
---
