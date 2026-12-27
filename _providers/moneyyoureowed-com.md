---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free public remote Model Context Protocol server (Streamable HTTP, protocol 2025-06-18, stateless, no authentication) exposing one read-only tool, answer_money_question, which takes a plain-language c
  name: Money You're Owed Catalog MCP Server
  slug: catalog-mcp-server
- description: A2A 1.0 agent ("Money You're Owed catalog agent", version 1.0.0) with a JSONRPC binding at https://agent.moneyyoureowed.com and one read-only skill, answer-money-questions, answering consumer question
  name: Money You're Owed Catalog Agent (A2A)
  slug: catalog-a2a-agent
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://moneyyoureowed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://moneyyoureowed.com/connect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moneyyoureowed.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moneyyoureowed.com/terms
- group: operate
  title: ''
  type: Contact
  url: mailto:hello@moneyyoureowed.com
- group: agent
  href: https://artifacts.apis.io/moneyyoureowed-com/mcp/moneyyoureowed-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moneyyoureowed-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/moneyyoureowed-com/a2a/moneyyoureowed-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moneyyoureowed-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/moneyyoureowed-com/well-known/moneyyoureowed-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moneyyoureowed-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/moneyyoureowed-com/llms/moneyyoureowed-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneyyoureowed-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/moneyyoureowed-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/moneyyoureowed-com/authentication/moneyyoureowed-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moneyyoureowed-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/moneyyoureowed-com/conformance/moneyyoureowed-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moneyyoureowed-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/moneyyoureowed-com/conventions/moneyyoureowed-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moneyyoureowed-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/moneyyoureowed-com/errors/moneyyoureowed-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moneyyoureowed-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moneyyoureowed-com/lifecycle/moneyyoureowed-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moneyyoureowed-com-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/moneyyoureowed-com/rate-limits/moneyyoureowed-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moneyyoureowed-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moneyyoureowed-com/plans/moneyyoureowed-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moneyyoureowed-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moneyyoureowed-com/data-model/moneyyoureowed-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moneyyoureowed-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/moneyyoureowed-com/regulatory/moneyyoureowed-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/moneyyoureowed-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://moneyyoureowed.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://moneyyoureowed.com/privacy
- group: auth
  href: https://artifacts.apis.io/moneyyoureowed-com/security/moneyyoureowed-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneyyoureowed-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/moneyyoureowed-com/terms/moneyyoureowed-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moneyyoureowed-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moneyyoureowed-com/privacy/moneyyoureowed-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moneyyoureowed-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moneyyoureowed-com/eligibility/moneyyoureowed-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moneyyoureowed-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/moneyyoureowed-com/data-license/moneyyoureowed-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moneyyoureowed-com-data-license.yml
created: '2026-09-19'
description: 'Money You''re Owed publishes plain-English US consumer money-recovery help — free official-route checklists (unclaimed property, airline refunds, EITC, medical bills, property tax) and one-time-purchase self-help kits such as Deposit Defender and DenialFix — and exposes its source-cited fact catalog to AI assistants through two free, anonymous, read-only agent surfaces: a remote MCP server at mcp.moneyyoureowed.com with a single answer_money_question tool, and an A2A 1.0 agent whose card is served from agent.moneyyoureowed.com. There is no REST API, SDK or developer program; the machine surface is agent-native by design.'
image: https://moneyyoureowed.com/social-card.png
layout: provider
mcp_servers:
- description: 'Money You''re Owed publishes ONE free, anonymous, read-only remote MCP server at https://mcp.moneyyoureowed.com/mcp (Streamable HTTP, protocol 2025-06-18, serverInfo moneyyoureowed-catalog-mcp 1.0.0). '
  name: Money You're Owed MCP Server
  slug: moneyyoureowed-com-mcp-yml
modified: '2026-09-19'
name: Money You're Owed
nav: Providers
network: true
overview: 'Money You''re Owed is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Finance, Consumer Rights, Money Recovery, and Legal Self-Help.


  Money You''re Owed''s developer surface includes documentation, authentication, and 24 more developer resources.'
plans:
- name: Money You're Owed Plans Pricing
  plan_count: 0
  slug: moneyyoureowed-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Money You're Owed Rate Limits
  slug: moneyyoureowed-com-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 18.4
      score: 27.2
      weight: 0.15
    base: 20.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.5
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 21.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/moneyyoureowed-com/moneyyoureowed-com-2026-10-11T111230.png
security:
- kind: authentication
  name: Money You're Owed Authentication
  slug: moneyyoureowed-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Money You're Owed Domain Security
  slug: moneyyoureowed-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: answer-money-recovery-question
  slug: moneyyoureowed-com-answer-money-recovery-question
  url: https://artifacts.apis.io/moneyyoureowed-com/skills/moneyyoureowed-com-answer-money-recovery-question.md
slug: moneyyoureowed-com
tags:
- Company
- Consumer Finance
- Consumer Rights
- Money Recovery
- Legal Self-Help
- Education
- Agents
- MCP
- A2A
- Agent-Native
website: https://moneyyoureowed.com/
---
