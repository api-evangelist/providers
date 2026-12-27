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
  name: Bank First Agentic Access
  operation_count: 19
  slug: bank-first-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr.bankfirst.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Bank First Banking Account Balances API
  slug: bank-first-banking-account-balances-api
- baseURL: https://public.cdr.bankfirst.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Bank First Banking Account Direct Debits API
  slug: bank-first-banking-account-direct-debits-api
- baseURL: https://public.cdr.bankfirst.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Bank First Banking Account Scheduled Payments API
  slug: bank-first-banking-account-scheduled-payments-api
- baseURL: https://public.cdr.bankfirst.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Bank First Banking Account Transactions API
  slug: bank-first-banking-account-transactions-api
- baseURL: https://public.cdr.bankfirst.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: Bank First Banking Accounts API
  slug: bank-first-banking-accounts-api
- baseURL: https://public.cdr.bankfirst.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Bank First Banking Payees API
  slug: bank-first-banking-payees-api
- baseURL: https://public.cdr.bankfirst.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: Bank First Banking Products API
  slug: bank-first-banking-products-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-bank-first-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-bank-first-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-bank-first-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-bank-first-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-bank-first-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-bank-first-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-bank-first-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/bank-first/capabilities/bank-first-capability-edges.yml
  title: Bank First Business Capability Map
  type: CapabilityMap
  url: capabilities/bank-first-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bank-first/agentic-access/bank-first-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-first-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bank-first/security/bank-first-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-first-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankfirst.com.au/
- group: company
  title: ''
  type: About
  url: https://www.bankfirst.com.au/about-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bankfirst.com.au/open-banking
- group: docs
  title: ''
  type: Documentation
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankfirst.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankfirst.com.au/disclosure-documents
- group: operate
  title: ''
  type: Support
  url: https://www.bankfirst.com.au/contact-us
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bankfirst.com.au/open-banking
- group: auth
  title: ''
  type: Compliance
  url: https://www.bankfirst.com.au/cdr-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bank-first
- group: auth
  href: https://artifacts.apis.io/bank-first/authentication/bank-first-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-first-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bank-first/scopes/bank-first-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bank-first-scopes.yml
- group: design
  href: https://artifacts.apis.io/bank-first/conventions/bank-first-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bank-first-conventions.yml
- group: design
  href: https://artifacts.apis.io/bank-first/errors/bank-first-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bank-first-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bank-first/lifecycle/bank-first-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bank-first-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bank-first/lifecycle/bank-first-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bank-first-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bank-first/conformance/bank-first-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-first-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bank-first/security/bank-first-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-first-domain-security.yml
- group: design
  href: https://artifacts.apis.io/bank-first/data-model/bank-first-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bank-first-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bank-first/mcp/bank-first-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bank-first-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bank-first/llms/bank-first-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bank-first-llms.txt
- group: other
  href: https://artifacts.apis.io/bank-first/overlays/bank-first-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-first-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bank-first/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bank-first/terms/bank-first-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bank-first-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bank-first/privacy/bank-first-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bank-first-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bank-first/eligibility/bank-first-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bank-first-eligibility.yml
created: '2026-07-20'
description: Bank First is an Australian customer-owned mutual bank headquartered in Hawthorn East, Victoria. Founded in 1972 as VTU Credit Union by members of the Victorian Teachers Union and rebranded from Victoria Teachers Mutual Bank in December 2017, it is owned by its 90,000-plus members rather than external shareholders and serves the education and healthcare communities with savings, loans, and insurance. As an Authorised Deposit-taking Institution, Bank First is a data holder under Australia's Consumer Data Right (CDR / Open Banking) and exposes a public, unauthenticated Product Reference Data API built to the Data Standards Body Consumer Data Standards, alongside an accreditation-gated consumer data sharing surface for Accredited Data Recipients.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-first.png
layout: provider
modified: '2026-07-21'
name: Bank First
nav: Providers
network: true
overview: 'Bank First publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The Bank First catalog on APIs.io includes 1 Spectral governance ruleset.


  Bank First''s developer surface includes documentation, support, getting-started guide, authentication, and 25 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bank First API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: bank-first-rules
scopes:
- name: Bank First Scopes
  scope_count: 7
  slug: bank-first-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 20.4
      score: 37.9
      weight: 0.15
    base: 49.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.47
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.6
    contract_governance: 31.8
    contract_quality: 51.3
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 52.5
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
    score: 37.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bank-first/bank-first-2026-07-21T114722.png
security:
- kind: authentication
  name: Bank First Authentication
  slug: bank-first-authentication
  summary_line: none/oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Bank First Domain Security
  slug: bank-first-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Look up Bank First banking products
  slug: bank-first-lookup-products
  url: https://artifacts.apis.io/bank-first/skills/bank-first-lookup-products.md
slug: bank-first
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Mutual Bank
- Product Reference Data
website: https://www.bankfirst.com.au/
---
