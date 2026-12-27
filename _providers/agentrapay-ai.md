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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 21.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Agentra Agentic Access
  operation_count: 7
  slug: agentrapay-ai-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.agentrapay.ai
  baseurl_source: declared
  description: The Agents API from Agentra — 2 operation(s) for agents.
  name: Agentra Agents API
  slug: agentrapay-ai-agents-api
- baseURL: https://api.agentrapay.ai
  baseurl_source: declared
  description: The Authorizations API from Agentra — 2 operation(s) for authorizations.
  name: Agentra Authorizations API
  slug: agentrapay-ai-authorizations-api
- baseURL: https://api.agentrapay.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Agentra — 1 operation(s) for health.
  name: Agentra Health API
  slug: agentrapay-ai-health-api
- baseURL: https://api.agentrapay.ai
  baseurl_source: declared
  description: The Trust API from Agentra — 1 operation(s) for trust.
  name: Agentra Trust API
  slug: agentrapay-ai-trust-api
- baseURL: https://api.agentrapay.ai
  baseurl_source: declared
  description: The Wallets API from Agentra — 1 operation(s) for wallets.
  name: Agentra Wallets API
  slug: agentrapay-ai-wallets-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/agentrapay-ai/capabilities/agentrapay-ai-capability-edges.yml
  title: Agentra Business Capability Map
  type: CapabilityMap
  url: capabilities/agentrapay-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/agentrapay-ai/vocabulary/agentrapay-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentrapay-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentrapay-ai/data-model/agentrapay-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentrapay-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/agentrapay-ai/agentic-access/agentrapay-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentrapay-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentrapay-ai/rules/agentrapay-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/agentrapay-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/agentrapay-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentrapay-ai/errors/agentrapay-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentrapay-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentrapay-ai/conformance/agentrapay-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentrapay-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentrapay-ai/llms/agentrapay-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentrapay-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/agentrapay-ai/hosts/agentrapay-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentrapay-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentrapay-ai/vendors/agentrapay-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentrapay-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentrapay-ai/security/agentrapay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentrapay-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentrapay.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agentrapay.ai/docs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentrapay.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentrapay.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/agentrapay-ai/terms/agentrapay-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentrapay-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentrapay-ai/privacy/agentrapay-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentrapay-ai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/agentrapay-ai/ai-preferences/agentrapay-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentrapay-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentrapay-ai/data-license/agentrapay-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentrapay-ai-data-license.yml
created: '2026-11-01'
description: Agentra provides trust infrastructure for autonomous AI agents, enabling identity verification, reputation scoring, and transaction authorization without custodial control. The platform supports MCP native integration, MPP and x402 protocols, offering a non‑custodial, tiered trust system for agents to transact safely on base mainnet. It includes features like bidirectional trust, mandate engine, and agent discovery, targeting the emerging agent economy.
json_schemas:
- name: AgentProfile
  property_count: 0
  slug: agentrapay-ai-agent-profile
- name: AgentRegistration
  property_count: 0
  slug: agentrapay-ai-agent-registration
- name: AuthorizationRequest
  property_count: 0
  slug: agentrapay-ai-authorization-request
- name: AuthorizationResponse
  property_count: 0
  slug: agentrapay-ai-authorization-response
- name: TrustScore
  property_count: 0
  slug: agentrapay-ai-trust-score
- name: WalletProvision
  property_count: 0
  slug: agentrapay-ai-wallet-provision
layout: provider
modified: '2026-11-01'
name: Agentra
nav: Providers
network: true
overview: 'Agentra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agents API, Authorizations API, Health API, and 2 more. Tagged areas include Identity Verification, Reputation Scoring, Transaction Authorization, Non-Custodial Wallet, and Agent Infrastructure.


  The Agentra catalog on APIs.io includes 1 Spectral governance ruleset.


  Agentra''s developer surface includes documentation and 19 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Agentra API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: agentrapay-ai-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.37
  coverage:
    artifact_dirs: 24
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 61.1
    developer_ergonomics: 11.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentrapay-ai/agentrapay-ai-2026-12-08T091810.png
security:
- kind: domain-security
  name: Agentra Domain Security
  slug: agentrapay-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: agentrapay-ai-payment-flow
  slug: agentrapay-ai-payment-flow
  url: https://artifacts.apis.io/agentrapay-ai/skills/agentrapay-ai-payment-flow.md
slug: agentrapay-ai
tags:
- Identity Verification
- Reputation Scoring
- Transaction Authorization
- Non-Custodial Wallet
- Agent Infrastructure
website: https://agentrapay.ai/
---
