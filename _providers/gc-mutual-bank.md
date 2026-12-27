---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: G&C Mutual Bank Agentic Access
  operation_count: 19
  slug: gc-mutual-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: G&C Mutual Bank Banking Account Balances API
  slug: gc-mutual-bank-banking-account-balances-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: G&C Mutual Bank Banking Account Direct Debits API
  slug: gc-mutual-bank-banking-account-direct-debits-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: G&C Mutual Bank Banking Account Scheduled Payments API
  slug: gc-mutual-bank-banking-account-scheduled-payments-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: G&C Mutual Bank Banking Account Transactions API
  slug: gc-mutual-bank-banking-account-transactions-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: G&C Mutual Bank Banking Accounts API
  slug: gc-mutual-bank-banking-accounts-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: G&C Mutual Bank Banking Payees API
  slug: gc-mutual-bank-banking-payees-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: G&C Mutual Bank Banking Products API
  slug: gc-mutual-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-gc-mutual-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-gc-mutual-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-gc-mutual-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-gc-mutual-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-gc-mutual-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-gc-mutual-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-gc-mutual-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/gc-mutual-bank/capabilities/gc-mutual-bank-capability-edges.yml
  title: G&C Mutual Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/gc-mutual-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gc-mutual-bank/agentic-access/gc-mutual-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gc-mutual-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gc-mutual-bank/security/gc-mutual-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gc-mutual-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gc-mutual-bank/authentication/gc-mutual-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gc-mutual-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gc-mutual-bank/scopes/gc-mutual-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gc-mutual-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/gc-mutual-bank/conventions/gc-mutual-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gc-mutual-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/gc-mutual-bank/errors/gc-mutual-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gc-mutual-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gc-mutual-bank/conformance/gc-mutual-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gc-mutual-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/gc-mutual-bank/lifecycle/gc-mutual-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gc-mutual-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/gc-mutual-bank/mcp/gc-mutual-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/gc-mutual-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gc-mutual-bank/llms/gc-mutual-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gc-mutual-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/gc-mutual-bank/overlays/gc-mutual-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gc-mutual-bank-cds-banking-products-overlay.yaml
- group: design
  href: https://artifacts.apis.io/gc-mutual-bank/data-model/gc-mutual-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gc-mutual-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/gc-mutual-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://unity.bank/
- group: docs
  title: ''
  type: Documentation
  url: https://unity.bank/about-us/corporate-information/open-banking/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unity.bank/about-us/privacy/
- group: operate
  title: ''
  type: Support
  url: https://unity.bank/talk-to-us/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://unity.bank/latest-news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unity-bank
- group: other
  href: https://artifacts.apis.io/gc-mutual-bank/privacy/gc-mutual-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gc-mutual-bank-privacy-policy.yml
created: '2026-07-20'
description: G&C Mutual Bank is an Australian customer-owned mutual bank and authorised deposit-taking institution (ADI) providing retail and business banking to its members, including home loans, transaction and savings accounts, and credit cards. It merged with Unity Bank effective 7 March 2025, with the combined entity renamed Unity Bank Limited from 1 July 2025; the G&C Mutual Bank brand and its digital banking host (gcmutualbank.com.au) remain operational during the multi-brand consolidation, while the public website gcmutual.bank now redirects to unity.bank. Under Australia's Consumer Data Right (CDR / Open Banking) the bank exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body (DSB) Consumer Data Standards, alongside the authenticated consumer-data (accounts and transactions) surface that is restricted to accredited data recipients under the CDR ADR model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gc-mutual-bank.png
layout: provider
modified: '2026-07-21'
name: G&C Mutual Bank
nav: Providers
network: true
overview: 'G&C Mutual Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The G&C Mutual Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  G&C Mutual Bank''s developer surface includes authentication, documentation, support, engineering blog, and 17 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: G&C Mutual Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: gc-mutual-bank-rules
scopes:
- name: G&C Mutual Bank Scopes
  scope_count: 9
  slug: gc-mutual-bank-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 20.4
      score: 30.5
      weight: 0.15
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 28.5
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gc-mutual-bank/gc-mutual-bank-2026-07-21T114725.png
security:
- kind: authentication
  name: G&C Mutual Bank Authentication
  slug: gc-mutual-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: G&C Mutual Bank Domain Security
  slug: gc-mutual-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Retrieve and compare G&C Mutual Bank banking products
  slug: gc-mutual-bank-list-products
  url: https://artifacts.apis.io/gc-mutual-bank/skills/gc-mutual-bank-list-products.md
slug: gc-mutual-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Mutual Bank
- Australia
website: https://unity.bank/
---
