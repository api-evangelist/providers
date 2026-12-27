---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Myagi Agentic Access
  operation_count: 6
  slug: myagi-bot-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://myagi.bot
  baseurl_source: declared
  description: The Contact API from Myagi — 1 operation(s) for contact.
  name: Myagi Contact API
  slug: myagi-bot-contact-api
- baseURL: https://myagi.bot
  baseurl_source: declared
  description: The Mcp API from Myagi — 1 operation(s) for mcp.
  name: Myagi MCP API
  slug: myagi-bot-mcp-api
- baseURL: https://myagi.bot
  baseurl_source: declared
  description: The .well Known API from Myagi — 3 operation(s) for .well known.
  name: Myagi .well Known API
  slug: myagi-bot-well-known-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/myagi-bot/capabilities/myagi-bot-capability-edges.yml
  title: Myagi Business Capability Map
  type: CapabilityMap
  url: capabilities/myagi-bot-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myagi-bot/agentic-access/myagi-bot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myagi-bot-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myagi-bot/rules/myagi-bot-rules.yml
  title: ''
  type: Spectral
  url: rules/myagi-bot-rules.yml
- group: design
  href: https://artifacts.apis.io/myagi-bot/errors/myagi-bot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myagi-bot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myagi-bot/conformance/myagi-bot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myagi-bot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myagi-bot/llms/myagi-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myagi-bot-llms.txt
- group: other
  href: https://artifacts.apis.io/myagi-bot/a2a/myagi-bot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/myagi-bot-a2a.yml
- group: agent
  href: https://artifacts.apis.io/myagi-bot/well-known/myagi-bot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myagi-bot-well-known.yml
- group: other
  href: https://artifacts.apis.io/myagi-bot/hosts/myagi-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myagi-bot-hosts.yml
- group: other
  href: https://artifacts.apis.io/myagi-bot/vendors/myagi-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myagi-bot-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://myagi.bot/scorecard/roadmap
- group: auth
  href: https://artifacts.apis.io/myagi-bot/scopes/myagi-bot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/myagi-bot-scopes.yml
- group: auth
  href: https://artifacts.apis.io/myagi-bot/authentication/myagi-bot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myagi-bot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myagi-bot/security/myagi-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myagi-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myagi.bot/
created: '2026-11-18'
description: Myagi provides a cloud‑agnostic governance plane for AI agents, enabling policy, budget, safety, and audit controls across any model vendor or cloud. The platform offers token‑cost governance without middle‑man margins, supporting private beta access and aiming to keep pricing power and flexibility for users.
layout: provider
modified: '2026-11-18'
name: Myagi
nav: Providers
network: true
overview: 'Myagi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Contact API, MCP API, and .well Known API. Tagged areas include AI Governance, Cloud, Governance, Privacy, and Security.


  The Myagi catalog on APIs.io includes 1 Spectral governance ruleset.


  Myagi''s developer surface includes authentication and 14 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Myagi API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: myagi-bot-rules
scopes:
- name: Myagi Scopes
  scope_count: 3
  slug: myagi-bot-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 52.9
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Myagi Authentication
  slug: myagi-bot-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Myagi Domain Security
  slug: myagi-bot-domain-security
  summary_line: TLSv1.3 · HSTS
slug: myagi-bot
tags:
- AI Governance
- Cloud
- Governance
- Privacy
- Security
- Company
website: https://myagi.bot/
---
