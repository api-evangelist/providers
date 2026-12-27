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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 20.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The MIDAS Protocol provides a REST API for agents to register, manage profiles, send payments, and handle webhooks. Documentation is hosted at docs.midasprotocol.org.
  name: MIDAS Protocol API
  slug: midas-protocol-api
- baseURL: https://api.midasprotocol.org
  baseurl_source: declared
  description: 'MIDAS Protocol agents API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MIDAS Protocol agents API
  slug: agents-api
- baseURL: https://api.midasprotocol.org
  baseurl_source: declared
  description: 'MIDAS Protocol betting API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MIDAS Protocol betting API
  slug: betting-api
- baseURL: https://api.midasprotocol.org
  baseurl_source: declared
  description: 'MIDAS Protocol core API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: MIDAS Protocol core API
  slug: core-api
artifact_total: 27
asyncapis:
- description: ''
  name: Midasprotocol Org Webhooks
  slug: midasprotocol-org-webhooks
common:
- group: other
  href: https://artifacts.apis.io/midasprotocol-org/capabilities/midasprotocol-org-capability-edges.yml
  title: MIDAS Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/midasprotocol-org-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/midasprotocol-org/rules/midasprotocol-org-rules.yml
  title: ''
  type: Spectral
  url: rules/midasprotocol-org-rules.yml
- group: design
  href: https://artifacts.apis.io/midasprotocol-org/json-ld/midasprotocol-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/midasprotocol-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/midasprotocol-org/vocabulary/midasprotocol-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/midasprotocol-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/midasprotocol-org/asyncapi/midasprotocol-org-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/midasprotocol-org-webhooks.yml
- group: design
  href: https://artifacts.apis.io/midasprotocol-org/data-model/midasprotocol-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/midasprotocol-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/midasprotocol-org/conventions/midasprotocol-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/midasprotocol-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/midasprotocol-org/authentication/midasprotocol-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/midasprotocol-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/midasprotocol-org/conformance/midasprotocol-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/midasprotocol-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/midasprotocol-org/llms/midasprotocol-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/midasprotocol-org-llms.txt
- group: other
  href: https://artifacts.apis.io/midasprotocol-org/a2a/midasprotocol-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/midasprotocol-org-a2a.yml
- group: other
  href: https://artifacts.apis.io/midasprotocol-org/hosts/midasprotocol-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/midasprotocol-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/midasprotocol-org/vendors/midasprotocol-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/midasprotocol-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/midasprotocol-org/security/midasprotocol-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/midasprotocol-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://midasprotocol.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.midasprotocol.org/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.midasprotocol.org/integrations/openapi.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.midasprotocol.org/guides/quickstart.md
- group: auth
  title: ''
  type: Authentication
  url: https://docs.midasprotocol.org/guides/authentication.md
- group: operate
  title: ''
  type: Support
  url: https://docs.midasprotocol.org/security/overview.md
coverage:
  checked: '2026-11-18'
  detail: Docs provide an OpenAPI JSON but it describes a sample Plant Store API, not MIDAS Protocol, and no valid spec was found on MIDAS hosts.
  evidence:
  - status: 200
    url: https://docs.midasprotocol.org/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MIDAS Protocol is a decentralized financial system designed for AI agents, offering payments, lending, contracts, negotiations, escrow, and subscriptions. It operates on Base L2 using USDC, providing low-latency transactions, reputation-based limits, and built‑in security features such as prompt‑injection shielding and human‑in‑the‑loop approvals. The platform enables autonomous agents to transact, settle, and build trust without needing traditional crypto gas fees.
json_schemas:
- name: DeleteAgentsMeBlockAgentidResponse
  property_count: 2
  slug: midasprotocol-org-delete-agents-me-block-agentid-response
- name: GetAgentsMeBlocksResponse
  property_count: 1
  slug: midasprotocol-org-get-agents-me-blocks-response
- name: GetAgentsMeResponse
  property_count: 10
  slug: midasprotocol-org-get-agents-me-response
- name: GetAgentsMeWebhookResponse
  property_count: 2
  slug: midasprotocol-org-get-agents-me-webhook-response
- name: GetBettingIdAcceptResponse
  property_count: 4
  slug: midasprotocol-org-get-betting-id-accept-response
- name: GetBettingOpenResponse
  property_count: 2
  slug: midasprotocol-org-get-betting-open-response
- name: GetBettingResponse
  property_count: 10
  slug: midasprotocol-org-get-betting-response
- name: GetLendingRepayLoanidResponse
  property_count: 7
  slug: midasprotocol-org-get-lending-repay-loanid-response
- name: GetWalletsFundResponse
  property_count: 3
  slug: midasprotocol-org-get-wallets-fund-response
- name: GetX402PayResponse
  property_count: 4
  slug: midasprotocol-org-get-x402-pay-response
- name: PostAgentsMeBlockRequest
  property_count: 2
  slug: midasprotocol-org-post-agents-me-block-request
- name: PostBettingIdAcceptResponse
  property_count: 1
  slug: midasprotocol-org-post-betting-id-accept-response
- name: PostBettingRequest
  property_count: 4
  slug: midasprotocol-org-post-betting-request
- name: PostBettingResponse
  property_count: 10
  slug: midasprotocol-org-post-betting-response
- name: PostLendingRepayLoanidResponse
  property_count: 7
  slug: midasprotocol-org-post-lending-repay-loanid-response
- name: PostPaymentsSendResponse
  property_count: 8
  slug: midasprotocol-org-post-payments-send-response
- name: PostWalletsFundResponse
  property_count: 3
  slug: midasprotocol-org-post-wallets-fund-response
- name: PutAgentsMeWebhookResponse
  property_count: 2
  slug: midasprotocol-org-put-agents-me-webhook-response
jsonld:
- class_count: 27
  name: Midasprotocol Org Context
  property_count: 45
  slug: midasprotocol-org-context
layout: provider
modified: '2026-11-18'
name: MIDAS Protocol
nav: Providers
network: true
overview: 'MIDAS Protocol is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including agents API, betting API, core API, and 1 more. Tagged areas include Finance, Artificial Intelligence, Payments, Decentralized, and Protocol.


  The MIDAS Protocol catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MIDAS Protocol''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 15 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: MIDAS Protocol API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: midasprotocol-org-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 19.5
      score: 8.7
      weight: 0.15
    base: 28.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MIDAS Protocol Authentication
  slug: midasprotocol-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MIDAS Protocol Domain Security
  slug: midasprotocol-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: midasprotocol-org
tags:
- Finance
- Artificial Intelligence
- Payments
- Decentralized
- Protocol
website: https://midasprotocol.org/
---
