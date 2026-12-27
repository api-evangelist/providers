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
  name: Summerland Bank Agentic Access
  operation_count: 19
  slug: summerland-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr-api.summerland.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Summerland Bank Banking Account Balances API
  slug: summerland-bank-banking-account-balances-api
- baseURL: https://public.cdr-api.summerland.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Summerland Bank Banking Account Direct Debits API
  slug: summerland-bank-banking-account-direct-debits-api
- baseURL: https://public.cdr-api.summerland.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Summerland Bank Banking Account Scheduled Payments API
  slug: summerland-bank-banking-account-scheduled-payments-api
- baseURL: https://public.cdr-api.summerland.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Summerland Bank Banking Account Transactions API
  slug: summerland-bank-banking-account-transactions-api
- baseURL: https://public.cdr-api.summerland.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Summerland Bank Banking Accounts API
  slug: summerland-bank-banking-accounts-api
- baseURL: https://public.cdr-api.summerland.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Summerland Bank Banking Payees API
  slug: summerland-bank-banking-payees-api
- baseURL: https://public.cdr-api.summerland.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Summerland Bank Banking Products API
  slug: summerland-bank-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-summerland-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-summerland-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-summerland-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-summerland-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-summerland-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-summerland-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-summerland-bank-banking-products-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.summerland.com.au/feed/
- group: other
  href: https://artifacts.apis.io/summerland-bank/capabilities/summerland-bank-capability-edges.yml
  title: Summerland Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/summerland-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/summerland-bank/agentic-access/summerland-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/summerland-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/summerland-bank/security/summerland-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/summerland-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.summerland.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.summerland.com.au/services/digital-and-payments/open-banking/
- group: docs
  title: ''
  type: Documentation
  url: https://www.summerland.com.au/services/digital-and-payments/open-banking/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/summerlandbank
- group: company
  title: ''
  type: Blog
  url: https://www.summerland.com.au/about-us/news-insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.summerland.com.au/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.summerland.com.au/legal-and-disclosure-documents/
- group: operate
  title: ''
  type: Support
  url: https://www.summerland.com.au/contact-us/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.summerland.com.au/services/digital-and-payments/open-banking/
- group: auth
  href: https://artifacts.apis.io/summerland-bank/authentication/summerland-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/summerland-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/summerland-bank/scopes/summerland-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/summerland-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/summerland-bank/conventions/summerland-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/summerland-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/summerland-bank/errors/summerland-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/summerland-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/summerland-bank/lifecycle/summerland-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/summerland-bank-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: design
  href: https://artifacts.apis.io/summerland-bank/conformance/summerland-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/summerland-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/summerland-bank/data-model/summerland-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/summerland-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/summerland-bank/mcp/summerland-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/summerland-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/summerland-bank/overlays/summerland-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/summerland-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/summerland-bank/llms/summerland-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/summerland-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/summerland-bank/skills/summerland-bank-product-reference-data.md
  title: ''
  type: AgentSkill
  url: skills/summerland-bank-product-reference-data.md
created: '2026-07-20'
description: 'Summerland Bank is a customer-owned (mutual) bank based in Lismore in the Northern Rivers region of New South Wales, Australia, tracing its origins to the former Summerland Credit Union (Summerland Financial Services Limited, ABN 21 087 650 360, AFSL and Australian Credit Licence 241167) and rebranded as Summerland Bank in 2023. As an APRA-regulated authorised deposit-taking institution (ADI) and certified B Corporation, it is owned by its customers rather than shareholders and has announced plans to merge with fellow customer-owned Regional Australia Bank. Under Australia''s Consumer Data Right (CDR / Open Banking), Summerland Bank operates as a data holder: it exposes a live, public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body (DSB) Consumer Data Standards, and offers accredited-recipient consumer data sharing to eligible customers through its app and internet banking under the ACCC/OAIC-governed CDR regime.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/summerland-bank.png
layout: provider
modified: '2026-10-06'
name: Summerland Bank
nav: Providers
network: true
overview: 'Summerland Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The Summerland Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  Summerland Bank''s developer surface includes documentation, engineering blog, support, getting-started guide, authentication, and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Summerland Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: summerland-bank-rules
scopes:
- name: Summerland Bank Scopes
  scope_count: 5
  slug: summerland-bank-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.32
      facet: regulatory
      mean: 20.4
      score: 35.9
      weight: 0.15
    base: 41.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.61
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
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
  previous_composite: 43.6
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
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/summerland-bank/summerland-bank-2026-07-21T114749.png
security:
- kind: authentication
  name: Summerland Bank Authentication
  slug: summerland-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 0 schemes
- kind: domain-security
  name: Summerland Bank Domain Security
  slug: summerland-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Query Summerland Bank product reference data
  slug: summerland-bank-product-reference-data
  url: https://artifacts.apis.io/summerland-bank/skills/summerland-bank-product-reference-data.md
slug: summerland-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Mutual Bank
website: https://www.summerland.com.au/
---
