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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Fordefi Agentic Access
  operation_count: 75
  slug: fordefi-agentic-access
  summary_line: 75 operations · 43 acting
api_count: 1
apis:
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to list the contacts in your address book.<br><br>To add/remove contacts, visit the Fordefi web console. See the <a href='https://docs.fordefi.com/user-guide/address-book'>us
  name: Fordefi Address Book API
  slug: fordefi-address-book-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to get information about the assets in your organization, including metadata, balances, and prices. <br><br> Fordefi supports native assets and fungible tokens on each of the
  name: Fordefi Assets API
  slug: fordefi-assets-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage audit logs. <br><br> Audit logs are used to track the actions of users in your organization.
  name: Fordefi Audit Log API
  slug: fordefi-audit-log-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage end-user authorization tokens used for Fordefi's WaaS solution.<br><br>Authorization tokens allow end users to authenticate with Fordefi. Each end user can have a m
  name: Fordefi Authorization Tokens API
  slug: fordefi-authorization-tokens-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage batch transactions on the Fordefi platform. <br><br> Batch transactions are currently supported only on Solana, for the purpose of supporting the `signAllTransactio
  name: Fordefi Batch Transactions API
  slug: fordefi-batch-transactions-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to get information about blockchains supported by Fordefi.
  name: Fordefi Blockchains API
  slug: fordefi-blockchains-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The Enclave Keys API from Fordefi — 1 operation(s) for enclave keys.
  name: Fordefi Enclave Keys API
  slug: fordefi-enclave-keys-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to manage WaaS end-users. <br><br> End users correspond to users of the platform who has integrated the Fordefi WaaS solution. For example, in the case of a retail platform, '
  name: Fordefi End Users API
  slug: fordefi-end-users-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage asynchronous actions such as data exports.
  name: Fordefi Exports API
  slug: fordefi-exports-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: The Organizations API from Fordefi — 4 operation(s) for organizations.
  name: Fordefi Organizations API
  slug: fordefi-organizations-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage swaps.
  name: Fordefi Swaps API
  slug: fordefi-swaps-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to manage transactions on the Fordefi platform. <br><br> A transaction represents an operation that can be one of the following: <ul> <li>An on-chain action that modifies blo'
  name: Fordefi Transactions API
  slug: fordefi-transactions-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to view your user groups. <br><br> User Groups are used to collectively manage policies and view permissions for a group of users. <br><br> The API is read-only. To manage us
  name: Fordefi User Groups API
  slug: fordefi-user-groups-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to get information about users in your Fordefi organization. There are several types of users in the Fordefi platform: - **Person**: A human user of the platform. - **API Use'
  name: Fordefi Users API
  slug: fordefi-users-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to view your vault groups. <br><br> Vault Groups are used to collectively manage policies and view permissions for a group of vaults. <br><br> The API is read-only. To manage
  name: Fordefi Vault Groups API
  slug: fordefi-vault-groups-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: These endpoints allow you to manage vaults. <br><br> A vault is the basic unit to manage funds. Each vault supports a single "chain family", such as EVM, Bitcoin, Solana, Cosmos, etc., determined by t
  name: Fordefi Vaults API
  slug: fordefi-vaults-api
- baseURL: https://api.fordefi.com/
  baseurl_source: declared
  description: 'These endpoints allow you to manually trigger your pre-configured webhooks.<br><br><a href=''https://docs.fordefi.com/reference/webhooks''>Use Webhooks</a> describes how to configure webhooks, validate '
  name: Fordefi Webhooks API
  slug: fordefi-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Fordefi Webhooks
  slug: fordefi-webhooks
collections:
- collection_type: open
  name: Fordefi Address Book API
  slug: open-fordefi-address-book-api
- collection_type: open
  name: Fordefi Address Book Assets API
  slug: open-fordefi-assets-api
- collection_type: open
  name: Fordefi Address Book Audit Log API
  slug: open-fordefi-audit-log-api
- collection_type: open
  name: Fordefi Address Book Authorization Tokens API
  slug: open-fordefi-authorization-tokens-api
- collection_type: open
  name: Fordefi Address Book Batch Transactions API
  slug: open-fordefi-batch-transactions-api
- collection_type: open
  name: Fordefi Address Book Blockchains API
  slug: open-fordefi-blockchains-api
- collection_type: open
  name: Fordefi Address Book Enclave Keys API
  slug: open-fordefi-enclave-keys-api
- collection_type: open
  name: Fordefi Address Book End Users API
  slug: open-fordefi-end-users-api
- collection_type: open
  name: Fordefi Address Book Exports API
  slug: open-fordefi-exports-api
- collection_type: open
  name: Fordefi Address Book Organizations API
  slug: open-fordefi-organizations-api
- collection_type: open
  name: Fordefi Address Book Swaps API
  slug: open-fordefi-swaps-api
- collection_type: open
  name: Fordefi Address Book Transactions API
  slug: open-fordefi-transactions-api
- collection_type: open
  name: Fordefi Address Book User Groups API
  slug: open-fordefi-user-groups-api
- collection_type: open
  name: Fordefi Address Book Users API
  slug: open-fordefi-users-api
- collection_type: open
  name: Fordefi Address Book Vault Groups API
  slug: open-fordefi-vault-groups-api
- collection_type: open
  name: Fordefi Address Book Vaults API
  slug: open-fordefi-vaults-api
- collection_type: open
  name: Fordefi Address Book Webhooks API
  slug: open-fordefi-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/fordefi/capabilities/fordefi-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fordefi-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fordefi/overview
- group: company
  title: ''
  type: Blog
  url: https://medium.com/fordefi
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/fordefi
- group: company
  title: ''
  type: Website
  url: https://fordefi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fordefi.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fordefi.com/developers/api-overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fordefi.com/api/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fordefi.com/developers/getting-started/create-an-api-user
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FordefiHQ
- group: company
  title: ''
  type: Blog
  url: https://blog.fordefi.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fordefi.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.fordefi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fordefi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fordefi.com/privacy-policy
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.fordefi.com/changelog/upcoming
- group: auth
  title: ''
  type: Compliance
  url: https://fordefi.com/solutions/mpc-security
- group: operate
  href: https://artifacts.apis.io/fordefi/changelog/fordefi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fordefi-changelog.yml
- group: design
  href: https://artifacts.apis.io/fordefi/lifecycle/fordefi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fordefi-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fordefi/authentication/fordefi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fordefi-authentication.yml
- group: design
  href: https://artifacts.apis.io/fordefi/conventions/fordefi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fordefi-conventions.yml
- group: design
  href: https://artifacts.apis.io/fordefi/conventions/fordefi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fordefi-conventions.yml
- group: design
  href: https://artifacts.apis.io/fordefi/errors/fordefi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fordefi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fordefi/data-model/fordefi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fordefi-data-model.yml
- group: design
  href: https://artifacts.apis.io/fordefi/asyncapi/fordefi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fordefi-webhooks.yml
- group: build
  href: https://artifacts.apis.io/fordefi/packages/fordefi-packages.yml
  title: ''
  type: Packages
  url: packages/fordefi-packages.yml
- group: build
  href: https://artifacts.apis.io/fordefi/packages/fordefi-packages.yml
  title: ''
  type: SDKs
  url: packages/fordefi-packages.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/mcp/fordefi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fordefi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/llms/fordefi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fordefi-llms.txt
- group: other
  href: https://artifacts.apis.io/fordefi/overlays/fordefi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fordefi-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/fordefi/conformance/fordefi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fordefi-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fordefi/security/fordefi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fordefi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fordefi/security/fordefi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fordefi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fordefi/agentic-access/fordefi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fordefi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fordefi/terms/fordefi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fordefi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fordefi/privacy/fordefi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fordefi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fordefi/compliance/fordefi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fordefi-compliance.yml
- group: other
  href: https://artifacts.apis.io/fordefi/eligibility/fordefi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fordefi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fordefi/ai-preferences/fordefi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fordefi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fordefi/data-license/fordefi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fordefi-data-license.yml
created: '2026-07-17'
description: Fordefi is an institutional MPC (multi-party computation) wallet and digital-asset security platform for DeFi, trading, and on-chain payments. Its developer API lets teams programmatically create vaults across 10+ blockchain families (EVM, Bitcoin, Solana, Cosmos and more), manage addresses and assets, and build, approve, sign, and broadcast transactions under a policy engine with built-in AML screening and audit logging. Authentication combines a Bearer JWT access token with ECDSA (NIST P-256) request signing by a registered API Signer; state-changing calls support idempotency and a signed webhook event surface for real-time monitoring. Fordefi is SOC 2 Type II certified. This profile was enriched by the API Evangelist pipeline from Fordefi's public OpenAPI and developer documentation.
image: https://cdn.prod.website-files.com/634ff29071ccb50e6fb7f68e/6368e19b2728473fafde3adb_fordefi.jpeg
layout: provider
modified: '2026-10-06'
name: Fordefi
nav: Providers
network: true
overview: 'Fordefi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Address Book API, Assets API, Audit Log API, and 14 more. Tagged areas include Company, Security, Cryptocurrency, Digital Assets, and Wallets.


  The Fordefi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fordefi''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, changelog, authentication, and 34 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Fordefi API Rules
  rule_count: 61
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 16
  slug: fordefi-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 19.5
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.21
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 66.2
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/fordefi/fordefi-2026-07-25T214929.png
security:
- kind: authentication
  name: Fordefi Authentication
  slug: fordefi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fordefi Domain Security
  slug: fordefi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fordefi Trust Center
  slug: fordefi-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Create, sign and monitor a transaction
  slug: fordefi-create-and-approve-transaction
- name: Create a vault and generate a receiving address
  slug: fordefi-create-vault-and-address
- name: Transfer assets and track to completion
  slug: fordefi-transfer-and-track
slug: fordefi
tags:
- Company
- Security
- Cryptocurrency
- Digital Assets
- Wallets
- Custody
- Blockchain
- DeFi
- MPC
- Payments
website: https://fordefi.com/
---
