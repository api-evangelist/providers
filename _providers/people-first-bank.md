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
  name: People First Bank Agentic Access
  operation_count: 19
  slug: people-first-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.openbanking.peoplefirstbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: People First Bank Banking Account Balances API
  slug: people-first-bank-banking-account-balances-api
- baseURL: https://public.openbanking.peoplefirstbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: People First Bank Banking Account Direct Debits API
  slug: people-first-bank-banking-account-direct-debits-api
- baseURL: https://public.openbanking.peoplefirstbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: People First Bank Banking Account Scheduled Payments API
  slug: people-first-bank-banking-account-scheduled-payments-api
- baseURL: https://public.openbanking.peoplefirstbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: People First Bank Banking Account Transactions API
  slug: people-first-bank-banking-account-transactions-api
- baseURL: https://public.openbanking.peoplefirstbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: People First Bank Banking Accounts API
  slug: people-first-bank-banking-accounts-api
- baseURL: https://public.openbanking.peoplefirstbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: People First Bank Banking Payees API
  slug: people-first-bank-banking-payees-api
- baseURL: https://public.openbanking.peoplefirstbank.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: People First Bank Banking Products API
  slug: people-first-bank-banking-products-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-people-first-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-people-first-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-people-first-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-people-first-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-people-first-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-people-first-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-people-first-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/people-first-bank/capabilities/people-first-bank-capability-edges.yml
  title: People First Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/people-first-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/people-first-bank/security/people-first-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/people-first-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/people-first-bank/authentication/people-first-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/people-first-bank-authentication.yml
- group: agent
  href: https://artifacts.apis.io/people-first-bank/agentic-access/people-first-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/people-first-bank-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/people-first-bank/errors/people-first-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/people-first-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/people-first-bank/conventions/people-first-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/people-first-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/people-first-bank/conformance/people-first-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/people-first-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/people-first-bank/lifecycle/people-first-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/people-first-bank-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/people-first-bank/mcp/people-first-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/people-first-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/people-first-bank/llms/people-first-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/people-first-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/people-first-bank/overlays/people-first-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/people-first-bank-cds-banking-products-overlay.yaml
- group: design
  href: https://artifacts.apis.io/people-first-bank/data-model/people-first-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/people-first-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/people-first-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.peoplefirstbank.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.peoplefirstbank.com.au/help-and-support/open-banking/open-banking-for-developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.peoplefirstbank.com.au/help-and-support/open-banking
- group: start
  title: ''
  type: GettingStarted
  url: https://www.peoplefirstbank.com.au/help-and-support/open-banking/open-banking-for-developers
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#consumer-data-standards-banking-apis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/people-first-bank
- group: company
  title: ''
  type: Blog
  url: https://www.peoplefirstbank.com.au/help-and-support/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.peoplefirstbank.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.peoplefirstbank.com.au/disclaimer
- group: operate
  title: ''
  type: Support
  url: https://www.peoplefirstbank.com.au/help-and-support/contact-us
- group: commercial
  href: https://artifacts.apis.io/people-first-bank/terms/people-first-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/people-first-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/people-first-bank/eligibility/people-first-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/people-first-bank-eligibility.yml
created: '2026-07-20'
description: People First Bank is an Australian customer-owned mutual bank, trading name of Heritage and People's Choice Ltd (ABN 11 087 651 125), formed from the 2023 merger of Heritage Bank and People's Choice Credit Union and carrying more than 150 years of combined mutual heritage. As a B Corp certified, member-owned authorised deposit-taking institution (ADI), it offers everyday transaction and savings accounts, home, personal and car loans, and insurance across digital channels and a national branch network. Under Australia's Consumer Data Right (CDR / open banking), the bank exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body Consumer Data Standards; consumer data sharing beyond PRD runs through the accredited data recipient model secured with OAuth2/OIDC (FAPI) rather than a general-purpose public developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/people-first-bank.png
layout: provider
modified: '2026-07-21'
name: People First Bank
nav: Providers
network: true
overview: 'People First Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The People First Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  People First Bank''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, support, and 19 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: People First Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: people-first-bank-rules
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 20.4
      score: 28.4
      weight: 0.15
    base: 42.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.16
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.8
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 44.2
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
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/people-first-bank/people-first-bank-2026-07-21T114746.png
security:
- kind: authentication
  name: People First Bank Authentication
  slug: people-first-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: People First Bank Domain Security
  slug: people-first-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Look up People First Bank banking products
  slug: people-first-bank-product-lookup
  url: https://artifacts.apis.io/people-first-bank/skills/people-first-bank-product-lookup.md
slug: people-first-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.peoplefirstbank.com.au/
---
