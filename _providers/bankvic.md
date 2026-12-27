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
  name: BankVic Agentic Access
  operation_count: 19
  slug: bankvic-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://ib.bankvic.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: BankVic Banking Account Balances API
  slug: bankvic-banking-account-balances-api
- baseURL: https://ib.bankvic.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: BankVic Banking Account Direct Debits API
  slug: bankvic-banking-account-direct-debits-api
- baseURL: https://ib.bankvic.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: BankVic Banking Account Scheduled Payments API
  slug: bankvic-banking-account-scheduled-payments-api
- baseURL: https://ib.bankvic.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: BankVic Banking Account Transactions API
  slug: bankvic-banking-account-transactions-api
- baseURL: https://ib.bankvic.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: BankVic Banking Accounts API
  slug: bankvic-banking-accounts-api
- baseURL: https://ib.bankvic.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: BankVic Banking Payees API
  slug: bankvic-banking-payees-api
- baseURL: https://ib.bankvic.com.au/openbanking/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: BankVic Banking Products API
  slug: bankvic-banking-products-api
arazzos:
- description: 'For an accredited Data Recipient (ADR) holding an active consumer consent: list the member''s accounts, read one account''s current balance, then page its transactions. Requires the CDR OIDC/FAPI 2.0 au'
  name: BankVic consented account data overview
  slug: bankvic-account-data-overview
- description: Discover BankVic's public product catalogue then drill into one product's full terms via the unauthenticated CDR Product Reference Data (PRD) surface. Runnable as-is against the live endpoint (no cons
  name: BankVic product discovery
  slug: bankvic-product-discovery
artifact_total: 22
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-bankvic-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-bankvic-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-bankvic-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-bankvic-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-bankvic-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-bankvic-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-bankvic-banking-products-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.bankvic.com.au/our-story/news/
- group: other
  href: https://artifacts.apis.io/bankvic/capabilities/bankvic-capability-edges.yml
  title: BankVic Business Capability Map
  type: CapabilityMap
  url: capabilities/bankvic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bankvic/agentic-access/bankvic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bankvic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bankvic/security/bankvic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankvic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bankvic/authentication/bankvic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bankvic-authentication.yml
- group: design
  href: https://artifacts.apis.io/bankvic/errors/bankvic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bankvic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bankvic/conventions/bankvic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bankvic-conventions.yml
- group: design
  href: https://artifacts.apis.io/bankvic/conformance/bankvic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bankvic-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://uat.bankvic.com.au/documents/95c3605a8cf64a12ae35608ca0188c73.pdf
- group: auth
  href: https://artifacts.apis.io/bankvic/scopes/bankvic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bankvic-scopes.yml
- group: design
  href: https://artifacts.apis.io/bankvic/arazzo/bankvic-product-discovery.yml
  title: BankVic product discovery
  type: Arazzo
  url: arazzo/bankvic-product-discovery.yml
- group: design
  href: https://artifacts.apis.io/bankvic/arazzo/bankvic-account-data-overview.yml
  title: BankVic consented account data overview
  type: Arazzo
  url: arazzo/bankvic-account-data-overview.yml
- group: design
  href: https://artifacts.apis.io/bankvic/lifecycle/bankvic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bankvic-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/bankvic/data-model/bankvic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bankvic-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bankvic/mcp/bankvic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bankvic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bankvic/llms/bankvic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankvic-llms.txt
- group: other
  href: https://artifacts.apis.io/bankvic/overlays/bankvic-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bankvic-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bankvic/skills/bankvic-product-reference-data.md
  title: ''
  type: AgentSkill
  url: skills/bankvic-product-reference-data.md
- group: company
  title: ''
  type: Website
  url: https://www.bankvic.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bankvic.com.au/get-help/open-banking/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bankvic.com.au/get-help/open-banking/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bankvic.com.au/get-help/open-banking/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#cdr-banking-api_get-products
- group: operate
  title: ''
  type: Support
  url: https://www.bankvic.com.au/get-help/
- group: start
  title: ''
  type: SignUp
  url: https://www.bankvic.com.au/join-bankvic/
- group: start
  title: ''
  type: Login
  url: https://ib.bankvic.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.intelligencebank.com/au/share/NZw2/RVzr/yzJw/original/BankVic+Terms+%26+Conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cdn.intelligencebank.com/au/share/NZw2/19DD/6daB/original/Privacy+Policy
created: '2026-07-20'
description: BankVic is an Australian customer-owned mutual bank and the trading name of Police Financial Services Limited, an authorised deposit-taking institution (ADI) founded in 1974 and headquartered in Melbourne, Victoria. Member-owned rather than shareholder-driven, it has served Victoria's police, health, and emergency-services communities and the broader Victorian public under a "people before profits" ethos for more than fifty years, offering everyday accounts, home and personal loans, term deposits, credit cards, and insurance. As a regulated ADI, BankVic participates in Australia's Consumer Data Right (CDR / Open Banking) regime and exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body (DSB) Consumer Data Standards, alongside its consented, ADR-mediated consumer data-sharing surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bankvic.png
layout: provider
modified: '2026-10-06'
name: BankVic
nav: Providers
network: true
overview: 'BankVic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The BankVic catalog on APIs.io includes 1 Spectral governance ruleset.


  BankVic''s developer surface includes engineering blog, authentication, documentation, getting-started guide, API reference, support, signup flow, and 22 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: BankVic API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: bankvic-rules
scopes:
- name: BankVic Scopes
  scope_count: 9
  slug: bankvic-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 20.4
      score: 34.1
      weight: 0.15
    base: 41.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.55
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bankvic/bankvic-2026-07-21T114709.png
security:
- kind: authentication
  name: BankVic Authentication
  slug: bankvic-authentication
  summary_line: none-public/oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: BankVic Domain Security
  slug: bankvic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Query BankVic product reference data
  slug: bankvic-product-reference-data
  url: https://artifacts.apis.io/bankvic/skills/bankvic-product-reference-data.md
slug: bankvic
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.bankvic.com.au/
---
