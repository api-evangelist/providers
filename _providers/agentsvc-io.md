---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pay‑per‑call web services for AI agents via x402 protocol.
  name: agentsvc.io API
  slug: agentsvc-io-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/agentsvc-io/plans/agentsvc-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentsvc-io-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/agentsvc-io/sandbox/agentsvc-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentsvc-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://agentsvc.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/agentsvc-io/authentication/agentsvc-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsvc-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentsvc-io/conformance/agentsvc-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsvc-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentsvc-io/llms/agentsvc-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsvc-io-llms.txt
- group: other
  href: https://artifacts.apis.io/agentsvc-io/a2a/agentsvc-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentsvc-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/agentsvc-io/mcp/agentsvc-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentsvc-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentsvc-io/mcp/agentssvc-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentssvc-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/agentsvc-io/well-known/agentsvc-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentsvc-io-security.txt
- group: agent
  href: https://artifacts.apis.io/agentsvc-io/well-known/agentsvc-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentsvc-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentsvc-io/hosts/agentsvc-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentsvc-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentsvc.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentsvc.io/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://agentsvc.io/docs
- group: auth
  href: https://artifacts.apis.io/agentsvc-io/security/agentsvc-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentsvc-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentsvc-io/security/agentsvc-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsvc-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentsvc.io/
- group: commercial
  href: https://artifacts.apis.io/agentsvc-io/terms/agentsvc-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentsvc-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentsvc-io/privacy/agentsvc-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentsvc-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentsvc-io/eligibility/agentsvc-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentsvc-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentsvc-io/ai-preferences/agentsvc-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentsvc-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentsvc-io/data-license/agentsvc-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentsvc-io-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentsvc.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentsvc.io/.well-known/skills/index.json
created: '2026-11-01'
description: Agentsvc.io is a pay‑per‑call API marketplace that enables AI agents to purchase a wide range of web services on demand. It offers over 127 endpoints covering web scraping, content summarization, data extraction, citation, document conversion, compliance checks, crypto data, and more, all billed in USDC across multiple blockchains. The platform requires no account or API key, providing instant access via the x402 payment protocol.
layout: provider
mcp_servers:
- description: Remote MCP server at agentsvc.io.
  name: Agentsvc MCP Server
  slug: agentssvc-io-mcp-yml
modified: '2026-11-01'
name: Agentsvc
nav: Providers
network: true
overview: 'Agentsvc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Payments, Web Services, and Agents.


  Agentsvc''s developer surface includes sandbox, authentication, API reference, and 22 more developer resources.'
plans:
- name: Agentsvc Plans Pricing
  plan_count: 1
  slug: agentsvc-io-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 19.5
      score: 26.5
      weight: 0.15
    base: 26.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 20
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentsvc-io/agentsvc-io-2026-12-08T091856.png
security:
- kind: authentication
  name: Agentsvc Authentication
  slug: agentsvc-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Agentsvc Domain Security
  slug: agentsvc-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agentsvc Vulnerability Disclosure
  slug: agentsvc-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agentsvc-io
tags:
- Artificial Intelligence
- Marketplace
- Payments
- Web Services
- Agents
website: https://agentsvc.io/
---
