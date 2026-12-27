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
  name: Defence Bank Agentic Access
  operation_count: 19
  slug: defence-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://product.defencebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Defence Bank Banking Account Balances API
  slug: defence-bank-banking-account-balances-api
- baseURL: https://product.defencebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Defence Bank Banking Account Direct Debits API
  slug: defence-bank-banking-account-direct-debits-api
- baseURL: https://product.defencebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Defence Bank Banking Account Scheduled Payments API
  slug: defence-bank-banking-account-scheduled-payments-api
- baseURL: https://product.defencebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Defence Bank Banking Account Transactions API
  slug: defence-bank-banking-account-transactions-api
- baseURL: https://product.defencebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Defence Bank Banking Accounts API
  slug: defence-bank-banking-accounts-api
- baseURL: https://product.defencebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Defence Bank Banking Payees API
  slug: defence-bank-banking-payees-api
- baseURL: https://product.defencebank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Defence Bank Banking Products API
  slug: defence-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-defence-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-defence-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-defence-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-defence-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-defence-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-defence-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-defence-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/defence-bank/capabilities/defence-bank-capability-edges.yml
  title: Defence Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/defence-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/defence-bank/agentic-access/defence-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/defence-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/defence-bank/security/defence-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defence-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.defencebank.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.defencebank.com.au/tools-and-advice/open-banking/
- group: company
  title: ''
  type: Blog
  url: https://www.defencebank.com.au/intel
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.defencebank.com.au/tools-and-advice/legal-and-compliance/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.defencebank.com.au/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/defencebank
- group: start
  title: ''
  type: GettingStarted
  url: https://www.defencebank.com.au/tools-and-advice/open-banking/
- group: auth
  href: https://artifacts.apis.io/defence-bank/authentication/defence-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/defence-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/defence-bank/scopes/defence-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/defence-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/defence-bank/conventions/defence-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/defence-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/defence-bank/errors/defence-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/defence-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/defence-bank/lifecycle/defence-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/defence-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/defence-bank/conformance/defence-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/defence-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.defencebank.com.au/tools-and-advice/open-banking/
- group: design
  href: https://artifacts.apis.io/defence-bank/data-model/defence-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/defence-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/defence-bank/mcp/defence-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/defence-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/defence-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/defence-bank/llms/defence-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defence-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/defence-bank/overlays/defence-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/defence-bank-cds-banking-products-overlay.yaml
- group: other
  href: https://artifacts.apis.io/defence-bank/privacy/defence-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/defence-bank-privacy-policy.yml
created: '2026-07-20'
description: Defence Bank Limited is an Australian customer-owned (mutual) bank established in 1975 and headquartered in Melbourne, serving current and former Australian Defence Force personnel, Department of Defence employees, and their families as well as the broader community. As an APRA-regulated Authorised Deposit-taking Institution (ADI), it exists to return value to members rather than external shareholders. Under Australia's Consumer Data Right (CDR / Open Banking), Defence Bank operates as a data holder and exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards; deeper consumer-data sharing requires an accredited data recipient and the OAuth2/OIDC FAPI CDR authorization model.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/defence-bank.png
layout: provider
modified: '2026-07-21'
name: Defence Bank
nav: Providers
network: true
overview: 'Defence Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Defence Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Defence Bank''s developer surface includes documentation, engineering blog, support, getting-started guide, authentication, and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Defence Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: defence-bank-rules
scopes:
- name: Defence Bank Scopes
  scope_count: 5
  slug: defence-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 20.4
      score: 34.9
      weight: 0.15
    base: 41.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.09
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 39.1
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 44.1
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
    score: 34.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/defence-bank/defence-bank-2026-07-21T114721.png
security:
- kind: authentication
  name: Defence Bank Authentication
  slug: defence-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 2 schemes
- kind: domain-security
  name: Defence Bank Domain Security
  slug: defence-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: List and inspect Defence Bank banking products
  slug: defence-bank-list-banking-products
  url: https://artifacts.apis.io/defence-bank/skills/defence-bank-list-banking-products.md
slug: defence-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.defencebank.com.au/
---
