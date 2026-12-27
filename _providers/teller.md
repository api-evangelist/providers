---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Teller Agentic Access
  operation_count: 10
  slug: teller-agentic-access
  summary_line: 10 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.teller.io
  baseurl_source: declared
  description: Bank account management
  name: Teller Accounts API
  slug: teller-accounts-api
- baseURL: https://api.teller.io
  baseurl_source: declared
  description: Account holder identity information
  name: Teller Identity API
  slug: teller-identity-api
- baseURL: https://api.teller.io
  baseurl_source: declared
  description: Supported financial institutions
  name: Teller Institutions API
  slug: teller-institutions-api
- baseURL: https://api.teller.io
  baseurl_source: declared
  description: Account transaction history
  name: Teller Transactions API
  slug: teller-transactions-api
artifact_total: 31
asyncapis:
- description: AsyncAPI specification describing Teller's outbound webhook surface. Teller sends signed HTTPS POST callbacks to a developer-configured endpoint when notable events occur on enrollments and accounts (
  name: Teller Webhooks
  slug: teller-webhooks-asyncapi
- description: ''
  name: Teller Webhooks
  slug: teller-webhooks
collections:
- collection_type: open
  name: Teller Accounts API
  slug: open-teller-accounts-api
- collection_type: open
  name: Teller Accounts Identity API
  slug: open-teller-identity-api
- collection_type: open
  name: Teller Accounts Institutions API
  slug: open-teller-institutions-api
- collection_type: open
  name: Teller Accounts Transactions API
  slug: open-teller-transactions-api
- collection_type: open
  name: Teller API
  slug: open-teller
common:
- group: start
  href: https://artifacts.apis.io/teller/sandbox/teller-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/teller-sandbox.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://teller.io/docs/guides/quickstart/
- group: design
  href: https://artifacts.apis.io/teller/rules/teller-rules.yml
  title: ''
  type: Spectral
  url: rules/teller-rules.yml
- group: design
  href: https://artifacts.apis.io/teller/rules/teller-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/teller-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/teller/rules/teller-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/teller-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/teller/json-ld/teller-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teller-context.jsonld
- group: design
  href: https://artifacts.apis.io/teller/vocabulary/teller-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teller-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/teller/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/teller/asyncapi/teller-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/teller-webhooks.yml
- group: design
  href: https://artifacts.apis.io/teller/asyncapi/teller-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/teller-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/teller/data-model/teller-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teller-data-model.yml
- group: design
  href: https://artifacts.apis.io/teller/errors/teller-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/teller-problem-types.yml
- group: design
  href: https://artifacts.apis.io/teller/conformance/teller-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teller-conformance.yml
- group: other
  href: https://artifacts.apis.io/teller/hosts/teller-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teller-hosts.yml
- group: other
  href: https://artifacts.apis.io/teller/vendors/teller-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teller-vendors.yml
- group: build
  href: https://artifacts.apis.io/teller/packages/teller-packages.yml
  title: ''
  type: Packages
  url: packages/teller-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teller.io/legal/user/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teller.io/legal/user/privacy/
- group: commercial
  href: https://artifacts.apis.io/teller/plans/teller-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teller-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/teller/rate-limits/teller-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/teller-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/teller/finops/teller-finops.yml
  title: ''
  type: FinOps
  url: finops/teller-finops.yml
- group: other
  href: https://artifacts.apis.io/teller/capabilities/teller-capability-edges.yml
  title: Teller Business Capability Map
  type: CapabilityMap
  url: capabilities/teller-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/teller/agentic-access/teller-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teller-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/teller/security/teller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teller-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/teller/authentication/teller-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teller-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hello-teller
- group: company
  title: ''
  type: Website
  url: https://teller.io/
- group: docs
  title: ''
  type: Documentation
  url: https://teller.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://teller.io/docs/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tellerhq
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tellerhq/teller-ruby
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tellerhq/teller-connect-react
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tellerhq/iOS-SDK
- group: build
  title: ''
  type: SDKs
  url: https://github.com/tellerhq/teller-connect-android
- group: company
  title: ''
  type: Blog
  url: https://teller.io/blog
coverage:
  checked: '2026-12-11'
  detail: Teller provides HTML API reference but no OpenAPI/AsyncAPI/GraphQL spec was reachable.
  evidence:
  - status: timeout
    url: https://api.teller.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
description: Teller is a unified banking API that provides real-time access to bank accounts, transaction histories, balances, identity verification data, and payment initiation capabilities across a wide network of U.S. financial institutions. Developers can connect to thousands of banks and credit unions through a single, consistent integration, simplifying fintech development. The platform employs mutual TLS (mTLS) for secure application authentication and uses access tokens obtained via Teller Connect to ensure per‑account authorization, offering robust security and compliance for financial applications.
examples:
- key_count: 4
  name: Teller Get Balances Example
  slug: teller-get-balances-example
- key_count: 4
  name: Teller List Accounts Example
  slug: teller-list-accounts-example
- key_count: 4
  name: Teller List Transactions Example
  slug: teller-list-transactions-example
finops:
- has_sources: false
  method: generated
  name: Teller Finops
  primary_unit: request
  service_category: API
  slug: teller-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/teller.png
json_schemas:
- name: AccountBalances
  property_count: 4
  slug: teller-account-balances
- name: AccountDetails
  property_count: 3
  slug: teller-account-details
- name: AccountIdentity
  property_count: 11
  slug: teller-account-identity
- name: Teller Account
  property_count: 10
  slug: teller-account
- name: Institution
  property_count: 3
  slug: teller-institution
- name: Teller Transaction
  property_count: 10
  slug: teller-transaction
json_structures:
- name: Teller Banking Structure
  property_count: 0
  slug: teller-banking-structure
jsonld:
- class_count: 2
  name: Teller Context
  property_count: 7
  slug: teller-context
layout: provider
modified: '2026-05-30'
name: Teller
nav: Providers
network: true
overview: 'Teller publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Identity API, Institutions API, and 1 more. Tagged areas include Banking, Financial Data, Fintech, Open Banking, and Transaction.


  The Teller catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Teller''s developer surface includes sandbox, getting-started guide, authentication, documentation, engineering blog, and 30 more developer resources.'
plans:
- name: Teller Plans Pricing
  plan_count: 3
  slug: teller-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Teller Rate Limits
  slug: teller-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Teller — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: teller-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Teller — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: teller-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 12
  extends: []
  name: Teller API Rules
  rule_count: 12
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 5
  slug: teller-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 20.4
      score: 19.7
      weight: 0.15
    base: 49.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.91
  coverage:
    artifact_dirs: 34
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 66.8
    developer_ergonomics: 73.7
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/teller/teller-2026-10-11T130733.png
security:
- kind: authentication
  name: Teller Authentication
  slug: teller-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Teller Domain Security
  slug: teller-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teller
tags:
- Banking
- Financial Data
- Fintech
- Open Banking
- Transaction
- Unified API
website: https://teller.io/
---
