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
  name: BCU Bank Agentic Access
  operation_count: 19
  slug: bcu-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr-api.bcu.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: BCU Bank Banking Account Balances API
  slug: bcu-bank-banking-account-balances-api
- baseURL: https://public.cdr-api.bcu.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: BCU Bank Banking Account Direct Debits API
  slug: bcu-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr-api.bcu.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: BCU Bank Banking Account Scheduled Payments API
  slug: bcu-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr-api.bcu.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: BCU Bank Banking Account Transactions API
  slug: bcu-bank-banking-account-transactions-api
- baseURL: https://public.cdr-api.bcu.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: BCU Bank Banking Accounts API
  slug: bcu-bank-banking-accounts-api
- baseURL: https://public.cdr-api.bcu.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: BCU Bank Banking Payees API
  slug: bcu-bank-banking-payees-api
- baseURL: https://public.cdr-api.bcu.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: BCU Bank Banking Products API
  slug: bcu-bank-banking-products-api
artifact_total: 22
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-bcu-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-bcu-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-bcu-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-bcu-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-bcu-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-bcu-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-bcu-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/bcu-bank/capabilities/bcu-bank-capability-edges.yml
  title: BCU Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/bcu-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/bcu-bank/security/bcu-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bcu-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bcu-bank/security/bcu-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bcu-bank-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bcu-bank/agentic-access/bcu-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bcu-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bcu-bank/well-known/bcu-bank-security.txt
  title: ''
  type: Security
  url: well-known/bcu-bank-security.txt
- group: auth
  href: https://artifacts.apis.io/bcu-bank/well-known/bcu-bank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bcu-bank-security.txt
- group: agent
  href: https://artifacts.apis.io/bcu-bank/well-known/bcu-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bcu-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bcu-bank/authentication/bcu-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bcu-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bcu-bank/scopes/bcu-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bcu-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/bcu-bank/conventions/bcu-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bcu-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/bcu-bank/errors/bcu-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bcu-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bcu-bank/conformance/bcu-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bcu-bank-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bcu.com.au/consumer-data-right-policy/
- group: design
  href: https://artifacts.apis.io/bcu-bank/lifecycle/bcu-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bcu-bank-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bcu-bank/lifecycle/bcu-bank-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bcu-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bcu-bank/data-model/bcu-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bcu-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bcu-bank/mcp/bcu-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bcu-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/bcu-bank/overlays/bcu-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bcu-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bcu-bank/llms/bcu-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bcu-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/bcu-bank/skills/bcu-bank-lookup-products.md
  title: ''
  type: AgentSkill
  url: skills/bcu-bank-lookup-products.md
- group: agent
  href: https://artifacts.apis.io/bcu-bank/skills/bcu-bank-retrieve-accounts-and-transactions.md
  title: ''
  type: AgentSkill
  url: skills/bcu-bank-retrieve-accounts-and-transactions.md
- group: company
  title: ''
  type: Website
  url: https://www.bcu.com.au/
- group: company
  title: ''
  type: About
  url: https://www.bcu.com.au/about/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bcu.com.au/help-centre/open-banking/bcu-bank-products-api/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#cdr-banking-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bcu
- group: company
  title: ''
  type: Blog
  url: https://www.bcu.com.au/news-and-media/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bcu.com.au/important-information/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bcu.com.au/important-information/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bcu.com.au/help-centre/
- group: operate
  title: ''
  type: Contact
  url: https://www.bcu.com.au/contact/
- group: other
  href: https://artifacts.apis.io/bcu-bank/privacy/bcu-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bcu-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bcu-bank/compliance/bcu-bank-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bcu-bank-compliance.yml
created: '2026-07-20'
description: BCU Bank is a customer-owned banking brand operated by Police & Nurses Limited (ABN 69 087 651 876), the mutual bank formed when Bananacoast Community Credit Union merged into the P&N Group. Headquartered on the New South Wales north coast, BCU serves retail and business members with everyday accounts, savings, home and personal lending, and cards. As an Authorised Deposit-taking Institution, BCU is a Consumer Data Right (CDR) Data Holder that exposes a public, unauthenticated Product Reference Data (PRD) API under the DSB Consumer Data Standards, and supports consumer data sharing to accredited data recipients through the CDR consent and Open Banking model. BCU does not run a general-purpose developer portal; its programmatic surface is the standards-based CDR banking API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bcu-bank.png
layout: provider
modified: '2026-07-21'
name: BCU Bank
nav: Providers
network: true
overview: 'BCU Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The BCU Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  BCU Bank''s developer surface includes authentication, documentation, API reference, engineering blog, support, and 28 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: BCU Bank API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 2
  slug: bcu-bank-rules
scopes:
- name: BCU Bank Scopes
  scope_count: 5
  slug: bcu-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.11
      facet: regulatory
      mean: 20.4
      score: 47.8
      weight: 0.15
    base: 44.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.52
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 65.2
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 48.5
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
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bcu-bank/bcu-bank-2026-07-21T114720.png
security:
- kind: authentication
  name: BCU Bank Authentication
  slug: bcu-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 0 schemes
- kind: domain-security
  name: BCU Bank Domain Security
  slug: bcu-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BCU Bank Vulnerability Disclosure
  slug: bcu-bank-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: Look up BCU banking products (public)
  slug: bcu-bank-lookup-products
  url: https://artifacts.apis.io/bcu-bank/skills/bcu-bank-lookup-products.md
- name: Retrieve consented accounts, balances and transactions
  slug: bcu-bank-retrieve-accounts-and-transactions
  url: https://artifacts.apis.io/bcu-bank/skills/bcu-bank-retrieve-accounts-and-transactions.md
slug: bcu-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Mutual Bank
- Australia
website: https://www.bcu.com.au/
---
