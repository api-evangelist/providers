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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: AgentBank Agentic Access
  operation_count: 3
  slug: useagentbank-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://protocol.useagentbank.com
  baseurl_source: declared
  description: The Payouts API from AgentBank — 3 operation(s) for payouts.
  name: AgentBank Payouts API
  slug: useagentbank-payouts-api
artifact_total: 10
asyncapis:
- description: ''
  name: Useagentbank Webhooks
  slug: useagentbank-webhooks
common:
- group: other
  href: https://artifacts.apis.io/useagentbank/capabilities/useagentbank-capability-edges.yml
  title: AgentBank Business Capability Map
  type: CapabilityMap
  url: capabilities/useagentbank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/useagentbank/mcp/useagentbank-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/useagentbank-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/useagentbank/agentic-access/useagentbank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/useagentbank-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/rules/useagentbank-rules.yml
  title: ''
  type: Spectral
  url: rules/useagentbank-rules.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/json-ld/useagentbank-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useagentbank-context.jsonld
- group: design
  href: https://artifacts.apis.io/useagentbank/vocabulary/useagentbank-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useagentbank-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/useagentbank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/asyncapi/useagentbank-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/useagentbank-webhooks.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/data-model/useagentbank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useagentbank-data-model.yml
- group: operate
  href: https://artifacts.apis.io/useagentbank/changelog/useagentbank-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/useagentbank-changelog.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/conventions/useagentbank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/useagentbank-conventions.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/conventions/useagentbank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/useagentbank-conventions.yml
- group: auth
  href: https://artifacts.apis.io/useagentbank/authentication/useagentbank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useagentbank-authentication.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/errors/useagentbank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useagentbank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useagentbank/conformance/useagentbank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useagentbank-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useagentbank/llms/useagentbank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useagentbank-llms.txt
- group: other
  href: https://artifacts.apis.io/useagentbank/a2a/useagentbank-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/useagentbank-a2a.yml
- group: agent
  href: https://artifacts.apis.io/useagentbank/well-known/useagentbank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useagentbank-well-known.yml
- group: other
  href: https://artifacts.apis.io/useagentbank/hosts/useagentbank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useagentbank-hosts.yml
- group: other
  href: https://artifacts.apis.io/useagentbank/vendors/useagentbank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useagentbank-vendors.yml
- group: build
  href: https://artifacts.apis.io/useagentbank/packages/useagentbank-packages.yml
  title: ''
  type: SDKs
  url: packages/useagentbank-packages.yml
- group: build
  href: https://artifacts.apis.io/useagentbank/packages/useagentbank-packages.yml
  title: ''
  type: Packages
  url: packages/useagentbank-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://useagentbank.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.useagentbank.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.useagentbank.com/reference/mcp-overview
- group: auth
  href: https://artifacts.apis.io/useagentbank/security/useagentbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useagentbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useagentbank.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.useagentbank.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useagentbank.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useagentbank.com/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.useagentbank.com/getting-started/quickstart.md
- group: commercial
  href: https://artifacts.apis.io/useagentbank/terms/useagentbank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/useagentbank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/useagentbank/privacy/useagentbank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/useagentbank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/useagentbank/eligibility/useagentbank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/useagentbank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/useagentbank/ai-preferences/useagentbank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/useagentbank-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.useagentbank.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.useagentbank.com/.well-known/skills/index.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docs.useagentbank.com/mcp
  - status: 200
    url: https://useagentbank.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: AgentBank provides crypto‑backed banking services tailored for AI agents, enabling them to collect, hold, convert, and move money across the real‑world financial system. Through its Model Context Protocol (MCP) API, agents can initiate payments to bank accounts, QR codes, and crypto wallets, with human owners approving transactions and enforcing spending limits. The platform supports cross‑border stablecoin payments, compliance with financial regulations, and offers developer tools for seamless integration.
image: https://useagentbank.com/opengraph-image.jpg?opengraph-image.38-a9x557i8hq.jpg
json_schemas:
- name: PublicX402ExactSourceStart
  property_count: 5
  slug: useagentbank-public-x402-exact-source-start
- name: PublicX402FundingSubmitted
  property_count: 4
  slug: useagentbank-public-x402-funding-submitted
jsonld:
- class_count: 7
  name: Useagentbank Context
  property_count: 15
  slug: useagentbank-context
layout: provider
modified: '2026-10-20'
name: AgentBank
nav: Providers
network: true
overview: 'AgentBank publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Payouts API. Tagged areas include Company, Finance, Artificial Intelligence, Banking, and Cryptocurrency.


  The AgentBank catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AgentBank''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, and 32 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: AgentBank API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: useagentbank-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 20.4
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.03
  coverage:
    artifact_dirs: 31
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 68.4
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/useagentbank/useagentbank-2026-11-03T145520.png
security:
- kind: authentication
  name: AgentBank Authentication
  slug: useagentbank-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AgentBank Domain Security
  slug: useagentbank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: useagentbank-payout-flow
  slug: useagentbank-payout-flow
  url: https://artifacts.apis.io/useagentbank/skills/useagentbank-payout-flow.md
slug: useagentbank
tags:
- Company
- Finance
- Artificial Intelligence
- Banking
- Cryptocurrency
- Payments
website: https://useagentbank.com
---
