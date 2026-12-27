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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 10.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SolvScore Agentic Access
  operation_count: 9
  slug: solvscore-com-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- description: Credit scoring API for AI agents as documented at the SolvScore docs.
  name: SolvScore API
  slug: solvscore-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/solvscore-com/agentic-access/solvscore-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solvscore-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/solvscore-com/rules/solvscore-com-rules.yml
  title: ''
  type: Spectral
  url: rules/solvscore-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/solvscore-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/solvscore-com/errors/solvscore-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solvscore-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solvscore-com/conformance/solvscore-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solvscore-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solvscore-com/llms/solvscore-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solvscore-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/solvscore-com/well-known/solvscore-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solvscore-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/solvscore-com/hosts/solvscore-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/solvscore-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solvscore.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solvscore.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://solvscore.com/docs/
- group: auth
  href: https://artifacts.apis.io/solvscore-com/authentication/solvscore-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solvscore-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/solvscore-com/security/solvscore-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solvscore-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://solvscore.com/
created: '2026-11-25'
description: SolvScore provides a credit‑scoring and financial‑analytics service for AI agents and their operators. It reads public on‑chain activity, scores trust and solvency, and publishes those scores openly. Built by the AgentPay team, SolvScore operates as a non‑custodial service without requesting private keys, offering free enrollment API calls and transparent audit records.
image: https://solvscore.com/assets/og-card.jpg
layout: provider
modified: '2026-11-25'
name: SolvScore
nav: Providers
network: true
overview: 'SolvScore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Credit Scoring, Blockchain, and Finance.


  The SolvScore catalog on APIs.io includes 1 Spectral governance ruleset.


  SolvScore''s developer surface includes API reference, authentication, and 12 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: SolvScore API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: solvscore-com-rules
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 17.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SolvScore Authentication
  slug: solvscore-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SolvScore Domain Security
  slug: solvscore-com-domain-security
  summary_line: TLSv1.3
slug: solvscore-com
tags:
- Company
- Artificial Intelligence
- Credit Scoring
- Blockchain
- Finance
website: https://solvscore.com/
---
