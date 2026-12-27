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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 136
  human_in_the_loop: 8
  name: SAGOT Agentic Access
  operation_count: 136
  slug: sagots-com-agentic-access
  summary_line: 136 operations · 136 acting · 8 human-in-the-loop
api_count: 1
apis:
- description: The Operations API from SAGOT — 136 operation(s) for operations.
  name: SAGOT Operations API
  slug: sagots-com-operations-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/sagots-com/agentic-access/sagots-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sagots-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sagots-com/rules/sagots-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sagots-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/sagots-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sagots-com/conventions/sagots-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sagots-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/sagots-com/conventions/sagots-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sagots-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sagots-com/authentication/sagots-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sagots-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sagots-com/errors/sagots-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sagots-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sagots-com/conformance/sagots-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sagots-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sagots-com/llms/sagots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sagots-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sagots-com/well-known/sagots-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sagots-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sagots-com/hosts/sagots-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sagots-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://sagots.com/sign-in
- group: start
  title: ''
  type: GettingStarted
  url: https://sagots.com/docs/api-quickstart
- group: auth
  href: https://artifacts.apis.io/sagots-com/security/sagots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sagots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sagots.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sagots.com/docs
- group: other
  title: ''
  type: Developers
  url: https://sagots.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sagots.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sagots.com/terms
created: '2026-11-23'
description: SAGOT provides voice agents that can call, ask questions, and follow through on tasks, enabling businesses to automate conversations such as reservations, supply‑chain coordination, and customer support. The platform offers a workspace to design, test, and publish voice‑driven workflows, integrating with tools and data sources while maintaining clear boundaries and human oversight.
image: https://sagots.com/og.png
layout: provider
modified: '2026-11-23'
name: SAGOT
nav: Providers
network: true
overview: 'SAGOT publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Operations API. Tagged areas include Voice Agents, Automation, Conversational AI, Business Tools, and Software-as-a-Service.


  The SAGOT catalog on APIs.io includes 1 Spectral governance ruleset.


  SAGOT''s developer surface includes authentication, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: SAGOT API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: sagots-com-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.93
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 46.0
    developer_ergonomics: 34.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SAGOT Authentication
  slug: sagots-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SAGOT Domain Security
  slug: sagots-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: sagots-com-waitlist-management
  slug: sagots-com-waitlist-management
  url: https://artifacts.apis.io/sagots-com/skills/sagots-com-waitlist-management.md
slug: sagots-com
tags:
- Voice Agents
- Automation
- Conversational AI
- Business Tools
- Software-as-a-Service
website: https://sagots.com/
---
