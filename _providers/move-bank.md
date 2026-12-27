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
  - '{''url'': ''https://www.movebank.com.au/'', ''status'': 301, ''note'': ''declared website redirects to https://move.bank/ — a different registrable domain (movebank.com.au -> move.bank), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MOVE Bank Agentic Access
  operation_count: 19
  slug: move-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://openbanking.movebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: MOVE Bank Banking Account Balances API
  slug: move-bank-banking-account-balances-api
- baseURL: https://openbanking.movebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: MOVE Bank Banking Account Direct Debits API
  slug: move-bank-banking-account-direct-debits-api
- baseURL: https://openbanking.movebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: MOVE Bank Banking Account Scheduled Payments API
  slug: move-bank-banking-account-scheduled-payments-api
- baseURL: https://openbanking.movebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: MOVE Bank Banking Account Transactions API
  slug: move-bank-banking-account-transactions-api
- baseURL: https://openbanking.movebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: MOVE Bank Banking Accounts API
  slug: move-bank-banking-accounts-api
- baseURL: https://openbanking.movebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: MOVE Bank Banking Payees API
  slug: move-bank-banking-payees-api
- baseURL: https://openbanking.movebank.com.au/OpenBanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: MOVE Bank Banking Products API
  slug: move-bank-banking-products-api
arazzos:
- description: List MOVE Bank's public CDR banking products then fetch full detail for the first one — an unauthenticated, forkable Product Reference Data walkthrough.
  name: Discover MOVE Bank banking products
  slug: move-bank-discover-products
artifact_total: 21
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-move-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-move-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-move-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-move-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-move-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-move-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-move-bank-banking-products-api
common:
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: other
  href: https://artifacts.apis.io/move-bank/capabilities/move-bank-capability-edges.yml
  title: MOVE Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/move-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/move-bank/agentic-access/move-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/move-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/move-bank/security/move-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/move-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/move-bank/authentication/move-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/move-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/move-bank/scopes/move-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/move-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/move-bank/conventions/move-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/move-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/move-bank/errors/move-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/move-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/move-bank/conformance/move-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/move-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.movebank.com.au/reusable-documents/important-documents/cdr-policy/
- group: design
  href: https://artifacts.apis.io/move-bank/lifecycle/move-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/move-bank-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/move-bank/lifecycle/move-bank-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/move-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/move-bank/mcp/move-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/move-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/move-bank/llms/move-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/move-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/move-bank/overlays/move-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/move-bank-cds-banking-products-overlay.yaml
- group: design
  href: https://artifacts.apis.io/move-bank/data-model/move-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/move-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/move-bank/skills/move-bank-discover-products.md
  title: ''
  type: AgentSkill
  url: skills/move-bank-discover-products.md
- group: design
  href: https://artifacts.apis.io/move-bank/arazzo/move-bank-discover-products.yml
  title: Discover MOVE Bank banking products
  type: Arazzo
  url: arazzo/move-bank-discover-products.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.movebank.com.au/about-us/corporate-information/open-banking/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: company
  title: ''
  type: Website
  url: https://www.movebank.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openbanking.movebank.com.au/OpenBanking
- group: docs
  title: ''
  type: Documentation
  url: https://www.movebank.com.au/about-us/corporate-information/open-banking/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/movebanksocial
- group: company
  title: ''
  type: Blog
  url: https://www.movebank.com.au/about-us/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.movebank.com.au/about-us/corporate-information/privacy-policy-summary/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.movebank.com.au/about-us/corporate-information/conditions-of-use/
created: '2026-07-20'
description: MOVE Bank is a 100% customer-owned Australian mutual bank operated by MoveBank Ltd (ABN 91 087 651 090, AFSL/Australian credit licence 234 536), headquartered in Brisbane, Queensland. Founded in 1968 as Railways Credit Union to serve railway workers and their families, it rebranded to MOVE Bank in 2018 to serve the broader transport and logistics community nationally, and today manages more than $750 million in assets across transaction and savings accounts, term deposits, home and personal loans, and insurance. As an authorised deposit-taking institution, MOVE Bank participates in Australia's Consumer Data Right (CDR / Open Banking) as a data holder, exposing a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body's Consumer Data Standards, alongside the accredited, consent-based consumer data sharing surface governed by the CDR security profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/move-bank.png
layout: provider
modified: '2026-07-21'
name: MOVE Bank
nav: Providers
network: true
overview: 'MOVE Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The MOVE Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  MOVE Bank''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: MOVE Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: move-bank-rules
scopes:
- name: MOVE Bank Scopes
  scope_count: 9
  slug: move-bank-scopes
  summary_line: 9 scopes
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 20.4
      score: 28.1
      weight: 0.15
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.9
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 29.9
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
      standard: cdr-banking
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/move-bank/move-bank-2026-07-21T114734.png
security:
- kind: authentication
  name: MOVE Bank Authentication
  slug: move-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 0 schemes
- kind: domain-security
  name: MOVE Bank Domain Security
  slug: move-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Discover MOVE Bank banking products
  slug: move-bank-discover-products
  url: https://artifacts.apis.io/move-bank/skills/move-bank-discover-products.md
slug: move-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Mutual Bank
- Australia
- Product Reference Data
website: https://www.movebank.com.au/
---
