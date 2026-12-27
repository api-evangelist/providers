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
  name: Unity Bank Agentic Access
  operation_count: 19
  slug: unity-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Unity Bank Banking Account Balances API
  slug: unity-bank-banking-account-balances-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Unity Bank Banking Account Direct Debits API
  slug: unity-bank-banking-account-direct-debits-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Unity Bank Banking Account Scheduled Payments API
  slug: unity-bank-banking-account-scheduled-payments-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Unity Bank Banking Account Transactions API
  slug: unity-bank-banking-account-transactions-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Account endpoints
  name: Unity Bank Banking Accounts API
  slug: unity-bank-banking-accounts-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Unity Bank Banking Payees API
  slug: unity-bank-banking-payees-api
- baseURL: https://ibank.gcmutualbank.com.au/openbanking/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: Unity Bank Banking Products API
  slug: unity-bank-banking-products-api
artifact_total: 21
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-unity-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-unity-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-unity-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-unity-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-unity-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-unity-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-unity-bank-banking-products-api
common:
- group: commercial
  href: https://artifacts.apis.io/unity-bank/plans/unity-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unity-bank-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/unity-bank/capabilities/unity-bank-capability-edges.yml
  title: Unity Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/unity-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unity-bank/agentic-access/unity-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unity-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unity-bank/security/unity-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unity-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unity-bank/authentication/unity-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unity-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unity-bank/scopes/unity-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unity-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/unity-bank/conventions/unity-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unity-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/unity-bank/errors/unity-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unity-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unity-bank/lifecycle/unity-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unity-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/unity-bank/conformance/unity-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unity-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/unity-bank/data-model/unity-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unity-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/unity-bank/mcp/unity-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unity-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unity-bank/llms/unity-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unity-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/unity-bank/overlays/unity-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unity-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unity-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.unitybank.com.au/
- group: start
  title: ''
  type: Portal
  url: https://www.unitybank.com.au/about-us/corporate-information/public-apis/
- group: docs
  title: ''
  type: Documentation
  url: https://www.unity.bank/about-us/corporate-information/open-banking/
- group: company
  title: ''
  type: Blog
  url: https://www.unitybank.com.au/latest-news-blog/articles/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unitybank.com.au/help/rates-fees/view-all-rates-fees/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unitybank.com.au/about-us/corporate-information/disclosure-documents/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unitybank.com.au/about-us/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.unitybank.com.au/talk-to-us/contact-us/
- group: other
  href: https://artifacts.apis.io/unity-bank/privacy/unity-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unity-bank-privacy-policy.yml
created: '2026-07-20'
description: Unity Bank Limited (ABN 72 087 650 637, AFSL & Australian Credit Licence 238311, BSB 659 000) is an Australian member-owned mutual bank that consolidated the Unity Bank and Reliance Bank brands under a single Unity Bank identity. As an authorised deposit-taking institution (ADI) it offers transaction and savings accounts, term deposits, home loans, personal loans, credit cards, business banking, and wealth services to its members across Australia. Under the Australian Consumer Data Right (CDR / open banking), Unity Bank exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards, served on a shared CDR platform (ibank.gcmutualbank.com.au) and documented on the bank's public APIs page. Broader consumer data sharing follows the CDR Accredited Data Recipient (ADR) model and is out of scope of the public PRD surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unity-bank.png
layout: provider
modified: '2026-07-21'
name: Unity Bank
nav: Providers
network: true
overview: 'Unity Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The Unity Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Unity Bank''s developer surface includes authentication, developer portal, documentation, engineering blog, pricing, support, and 19 more developer resources.'
plans:
- name: Unity Bank Plans Pricing
  plan_count: 0
  slug: unity-bank-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Unity Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: unity-bank-rules
scopes:
- name: Unity Bank Scopes
  scope_count: 5
  slug: unity-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.4
      score: 29.0
      weight: 0.15
    base: 37.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.23
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 39.2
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
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/unity-bank/unity-bank-2026-07-21T114754.png
security:
- kind: authentication
  name: Unity Bank Authentication
  slug: unity-bank-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Unity Bank Domain Security
  slug: unity-bank-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: Unity Bank product reference lookup
  slug: unity-bank-product-reference-lookup
  url: https://artifacts.apis.io/unity-bank/skills/unity-bank-product-reference-lookup.md
slug: unity-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.unitybank.com.au/
---
