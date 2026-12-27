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
    openapi_examples: verified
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
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: P&N Bank Agentic Access
  operation_count: 19
  slug: pn-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr-api.pnbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: P&N Bank Banking Account Balances API
  slug: pn-bank-banking-account-balances-api
- baseURL: https://public.cdr-api.pnbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: P&N Bank Banking Account Direct Debits API
  slug: pn-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr-api.pnbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: P&N Bank Banking Account Scheduled Payments API
  slug: pn-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr-api.pnbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: P&N Bank Banking Account Transactions API
  slug: pn-bank-banking-account-transactions-api
- baseURL: https://public.cdr-api.pnbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: P&N Bank Banking Accounts API
  slug: pn-bank-banking-accounts-api
- baseURL: https://public.cdr-api.pnbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: P&N Bank Banking Payees API
  slug: pn-bank-banking-payees-api
- baseURL: https://public.cdr-api.pnbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: P&N Bank Banking Products API
  slug: pn-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-pn-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-pn-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-pn-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-pn-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-pn-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-pn-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-pn-bank-banking-products-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.pnbank.com.au/blog/
- group: other
  href: https://artifacts.apis.io/pn-bank/capabilities/pn-bank-capability-edges.yml
  title: P&N Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/pn-bank-capability-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://public.cdr-api.pnbank.com.au/cds-au/v1/discovery/status
- group: auth
  href: https://artifacts.apis.io/pn-bank/security/pn-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pn-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pn-bank/security/pn-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pn-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pn-bank/agentic-access/pn-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pn-bank-agentic-access.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pnbank.com.au/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/pn-bank/well-known/pn-bank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pn-bank-security.txt
- group: agent
  href: https://artifacts.apis.io/pn-bank/well-known/pn-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pn-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pn-bank/authentication/pn-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pn-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/pn-bank/conventions/pn-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pn-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/pn-bank/errors/pn-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pn-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pn-bank/conformance/pn-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pn-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/pn-bank/lifecycle/pn-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pn-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pn-bank/data-model/pn-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pn-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/pn-bank/mcp/pn-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/pn-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/pn-bank/overlays/pn-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pn-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pn-bank/llms/pn-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pn-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/pn-bank/skills/pn-bank-get-products.md
  title: ''
  type: AgentSkill
  url: skills/pn-bank-get-products.md
- group: company
  title: ''
  type: Website
  url: https://www.pnbank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pnbank.com.au/help-and-support/open-banking/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pnbank.com.au/important-information/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pnbank.com.au/important-information/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.pnbank.com.au/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/p&n-bank
- group: other
  href: https://artifacts.apis.io/pn-bank/privacy/pn-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pn-bank-privacy-policy.yml
created: '2026-07-20'
description: P&N Bank is the retail banking brand of Police & Nurses Limited (ABN 69 087 651 876, AFSL/Australian Credit Licence 240701), a customer-owned (mutual) bank owned by its members rather than shareholders and one of Western Australia's largest locally based banks, headquartered in Perth. It grew out of the Police & Nurses Credit Society and today sits within the broader P&N Group, which also operates the bcu brand on the New South Wales / Queensland east coast, offering everyday transaction and savings accounts, term deposits, home and personal loans, credit cards, and insurance. As an Authorised Deposit-taking Institution (ADI) it participates in Australia's Consumer Data Right (CDR / Open Banking), exposing a public, unauthenticated Product Reference Data (PRD) API built to the Data Standards Body (DSB) Consumer Data Standards; consumer data sharing beyond product reference data requires accredited data recipient status and the CDR OAuth2/OIDC FAPI authorization model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pn-bank.png
layout: provider
modified: '2026-10-06'
name: P&N Bank
nav: Providers
network: true
overview: 'P&N Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The P&N Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  P&N Bank''s developer surface includes engineering blog, authentication, documentation, support, and 22 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: P&N Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: pn-bank-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 20.4
      score: 32.0
      weight: 0.15
    base: 39.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.64
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.5
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 41.6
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pn-bank/pn-bank-2026-07-21T114741.png
security:
- kind: authentication
  name: P&N Bank Authentication
  slug: pn-bank-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: P&N Bank Domain Security
  slug: pn-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: P&N Bank Vulnerability Disclosure
  slug: pn-bank-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Look up P&N Bank banking products
  slug: pn-bank-get-products
  url: https://artifacts.apis.io/pn-bank/skills/pn-bank-get-products.md
slug: pn-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Customer Owned
- Product Reference Data
website: https://www.pnbank.com.au/
---
