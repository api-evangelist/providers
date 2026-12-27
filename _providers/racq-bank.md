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
  name: RACQ Bank Agentic Access
  operation_count: 19
  slug: racq-bank-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://cdrbank.racq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: RACQ Bank Banking Account Balances API
  slug: racq-bank-banking-account-balances-api
- baseURL: https://cdrbank.racq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: RACQ Bank Banking Account Direct Debits API
  slug: racq-bank-banking-account-direct-debits-api
- baseURL: https://cdrbank.racq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: RACQ Bank Banking Account Scheduled Payments API
  slug: racq-bank-banking-account-scheduled-payments-api
- baseURL: https://cdrbank.racq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: RACQ Bank Banking Account Transactions API
  slug: racq-bank-banking-account-transactions-api
- baseURL: https://cdrbank.racq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account endpoints
  name: RACQ Bank Banking Accounts API
  slug: racq-bank-banking-accounts-api
- baseURL: https://cdrbank.racq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Payee endpoints
  name: RACQ Bank Banking Payees API
  slug: racq-bank-banking-payees-api
- baseURL: https://cdrbank.racq.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: RACQ Bank Banking Products API
  slug: racq-bank-banking-products-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-racq-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-racq-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-racq-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-racq-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-racq-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-racq-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-racq-bank-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/racq-bank/capabilities/racq-bank-capability-edges.yml
  title: RACQ Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/racq-bank-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/racq-bank/agentic-access/racq-bank-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/racq-bank-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/racq-bank/security/racq-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/racq-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/racq-bank/authentication/racq-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/racq-bank-authentication.yml
- group: design
  href: https://artifacts.apis.io/racq-bank/conventions/racq-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/racq-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/racq-bank/errors/racq-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/racq-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/racq-bank/lifecycle/racq-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/racq-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/racq-bank/conformance/racq-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/racq-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/racq-bank/data-model/racq-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/racq-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/racq-bank/mcp/racq-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/racq-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/racq-bank/llms/racq-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/racq-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/racq-bank/overlays/racq-bank-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/racq-bank-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/racq-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.racq.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.racq.com.au/banking/open-banking/api-access
- group: start
  title: ''
  type: GettingStarted
  url: https://www.racq.com.au/banking/open-banking/api-access
- group: start
  title: ''
  type: Portal
  url: https://www.racq.com.au/banking/open-banking
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/racq/
- group: operate
  title: ''
  type: Support
  url: https://www.racq.com.au/banking/support-and-faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.racq.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.racq.com.au/legal
- group: other
  href: https://artifacts.apis.io/racq-bank/privacy/racq-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/racq-bank-privacy-policy.yml
created: '2026-07-20'
description: RACQ Bank is the retail banking division of RACQ (The Royal Automobile Club of Queensland), a member-owned mutual organisation and one of Queensland's largest clubs, long known for roadside assistance, insurance, and banking for its members. The bank is an Australian authorised deposit-taking institution (ADI) regulated by APRA, offering transaction and savings accounts, term deposits, home loans, personal loans, and credit cards. Its banking arm traces to QT Mutual Bank, which merged with RACQ in 2016. As an active data holder under Australia's Consumer Data Right (CDR / Open Banking), RACQ Bank exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards, alongside the accredited-data-recipient consumer-data-sharing channels mandated of every Australian bank.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/racq-bank.png
layout: provider
modified: '2026-07-21'
name: RACQ Bank
nav: Providers
network: true
overview: 'RACQ Bank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The RACQ Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  RACQ Bank''s developer surface includes authentication, documentation, getting-started guide, developer portal, support, and 17 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: RACQ Bank API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: racq-bank-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    base: 41.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.5
    contract_governance: 18.2
    contract_quality: 49.5
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 42.7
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
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/racq-bank/racq-bank-2026-07-21T114746.png
security:
- kind: authentication
  name: RACQ Bank Authentication
  slug: racq-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 0 schemes
- kind: domain-security
  name: RACQ Bank Domain Security
  slug: racq-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up RACQ Bank banking products
  slug: racq-bank-lookup-banking-products
  url: https://artifacts.apis.io/racq-bank/skills/racq-bank-lookup-banking-products.md
slug: racq-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
- Mutual
website: https://www.racq.com.au/
---
