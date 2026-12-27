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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 90
  human_in_the_loop: 4
  name: Ownera Agentic Access
  operation_count: 116
  slug: ownera-agentic-access
  summary_line: 116 operations · 90 acting · 4 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The Accounts API from Ownera, for accounts.
  name: Ownera Accounts API
  slug: ownera-accounts-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The attachments API from Ownera, for attachments.
  name: Ownera Attachments API
  slug: ownera-attachments-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The capabilities API from Ownera, for capabilities.
  name: Ownera Capabilities API
  slug: ownera-capabilities-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Access to Certificates
  name: Ownera Certificates API
  slug: ownera-certificates-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: endpoint to signal command processing
  name: Ownera command processing API
  slug: ownera-command-processing-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: endpoint to retrieve commands
  name: Ownera command retrieve API
  slug: ownera-command-retrieve-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Sync operations between custody adapter and finp2p node
  name: Ownera Custody API
  slug: ownera-custody-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Asset data retrieval (async)
  name: Ownera Data API
  slug: ownera-data-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Data provider adapter configuration and management
  name: Ownera Dataprovider API
  slug: ownera-dataprovider-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Discovery service operations
  name: Ownera Discovery API
  slug: ownera-discovery-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Documents storage
  name: Ownera Docs API
  slug: ownera-docs-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Escrow
  name: Ownera Escrow API
  slug: ownera-escrow-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The execution API from Ownera, for execution.
  name: Ownera Execution API
  slug: ownera-execution-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The health API from Ownera, for health.
  name: Ownera Health API
  slug: ownera-health-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Issuance
  name: Ownera Issuance API
  slug: ownera-issuance-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Cert-to-label mapping configuration and manual per-resource labels
  name: Ownera Labels API
  slug: ownera-labels-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Sync operations between ledger adapter and finp2p node
  name: Ownera Ledger API
  slug: ownera-ledger-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Management
  name: Ownera Management API
  slug: ownera-management-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Messaging
  name: Ownera Messages API
  slug: ownera-messages-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: sync long running operation results with the finp2p node
  name: Ownera Operation API
  slug: ownera-operation-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The operations API from Ownera, for operations.
  name: Ownera Operations API
  slug: ownera-operations-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Payments
  name: Ownera Payments API
  slug: ownera-payments-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The policies API from Ownera, for policies.
  name: Ownera Policies API
  slug: ownera-policies-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Access to Profiles
  name: Ownera Profiles API
  slug: ownera-profiles-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: The Signatures API from Ownera, for signatures.
  name: Ownera Signatures API
  slug: ownera-signatures-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Push subscription management
  name: Ownera Subscription API
  slug: ownera-subscription-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Token management
  name: Ownera Tokens API
  slug: ownera-tokens-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Transactions
  name: Ownera Transactions API
  slug: ownera-transactions-api
- baseURL: https://api.ownera.io
  baseurl_source: declared
  description: Workflow administration and control operations
  name: Ownera Workflow API
  slug: ownera-workflow-api
artifact_total: 46
asyncapis:
- description: ''
  name: Ownera Webhooks
  slug: ownera-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/ownera/agentic-access/ownera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ownera-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ownera/rules/ownera-rules.yml
  title: ''
  type: Spectral
  url: rules/ownera-rules.yml
- group: design
  href: https://artifacts.apis.io/ownera/json-ld/ownera-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ownera-context.jsonld
- group: design
  href: https://artifacts.apis.io/ownera/vocabulary/ownera-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ownera-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ownera/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ownera/asyncapi/ownera-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ownera-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ownera/data-model/ownera-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ownera-data-model.yml
- group: design
  href: https://artifacts.apis.io/ownera/conventions/ownera-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ownera-conventions.yml
- group: design
  href: https://artifacts.apis.io/ownera/conventions/ownera-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ownera-conventions.yml
- group: design
  href: https://artifacts.apis.io/ownera/errors/ownera-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ownera-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ownera/conformance/ownera-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ownera-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ownera/llms/ownera-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ownera-llms.txt
- group: agent
  href: https://artifacts.apis.io/ownera/well-known/ownera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ownera-well-known.yml
- group: other
  href: https://artifacts.apis.io/ownera/hosts/ownera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ownera-hosts.yml
- group: other
  href: https://artifacts.apis.io/ownera/vendors/ownera-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ownera-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.ownera.io/trust
- group: company
  title: ''
  type: Newsroom
  url: https://www.ownera.io/news
- group: company
  title: ''
  type: Blog
  url: https://www.ownera.io/news/https/hederafoundation/blog/ownera-and-hedera-advance-institutional-asset-tokenization
- group: start
  title: ''
  type: GettingStarted
  url: https://finp2p-docs.ownera.io/docs/introduction
- group: auth
  href: https://artifacts.apis.io/ownera/authentication/ownera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ownera-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ownera/security/ownera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ownera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ownera.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ownera.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ownera.io/terms-and-conditions
created: '2026-12-18'
description: Ownera, operating as XCap Ecosystem Ltd trading as Ownera, provides a tokenized treasury manager and multi‑chain SuperApps platform enabling financial institutions to orchestrate digital assets across blockchains. The company offers developers APIs for treasury management, cross‑market transactions, and digital finance orchestration, positioning itself as a bridge between traditional finance and decentralized ecosystems.
image: http://static1.squarespace.com/static/68e3debb1810a54c68f4d711/t/6a0223f0cfa3e81e12dd3de9/1784139877856/ownera_stacked-fullcolor-plain.png?format=1500w
json_schemas:
- name: adapterRetryStrategy
  property_count: 3
  slug: ownera-adapter-retry-strategy
- name: approvalConfigUpdate
  property_count: 4
  slug: ownera-approval-config-update
- name: createPolicyRequest
  property_count: 11
  slug: ownera-create-policy-request
- name: nodeCapabilities
  property_count: 7
  slug: ownera-node-capabilities
- name: tradingPolicy
  property_count: 12
  slug: ownera-trading-policy
- name: updatePolicyRequest
  property_count: 12
  slug: ownera-update-policy-request
jsonld:
- class_count: 120
  name: Ownera Context
  property_count: 125
  slug: ownera-context
layout: provider
modified: '2026-12-18'
name: Ownera
nav: Providers
network: true
overview: 'Ownera publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, Attachments API, Capabilities API, and 26 more. Tagged areas include Digital Asset Trading, Multi-Chain, Super Apps, Financial Institutions, and Application Orchestration.


  The Ownera catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Ownera''s developer surface includes engineering blog, getting-started guide, authentication, and 21 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ownera API Rules
  rule_count: 56
  severity_counts:
    error: 30
    hint: 0
    info: 4
    warn: 22
  slug: ownera-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.3
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 27.3
    discoverability: 91.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ownera Authentication
  slug: ownera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ownera Domain Security
  slug: ownera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: ownera-create-asset-profile-with-intent
  slug: ownera-create-asset-profile-with-intent
  url: https://artifacts.apis.io/ownera/skills/ownera-create-asset-profile-with-intent.md
- name: ownera-deposit-funds
  slug: ownera-deposit-funds
  url: https://artifacts.apis.io/ownera/skills/ownera-deposit-funds.md
- name: ownera-ledger-setup
  slug: ownera-ledger-setup
  url: https://artifacts.apis.io/ownera/skills/ownera-ledger-setup.md
- name: ownera-manage-subscription
  slug: ownera-manage-subscription
  url: https://artifacts.apis.io/ownera/skills/ownera-manage-subscription.md
- name: ownera-transfer-asset
  slug: ownera-transfer-asset
  url: https://artifacts.apis.io/ownera/skills/ownera-transfer-asset.md
slug: ownera
tags:
- Digital Asset Trading
- Multi-Chain
- Super Apps
- Financial Institutions
- Application Orchestration
website: https://www.ownera.io
---
