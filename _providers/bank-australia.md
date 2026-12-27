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
  name: Bank Australia Agentic Access
  operation_count: 19
  slug: bank-australia-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://public.cdr.bankaust.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: Bank Australia Banking Account Balances API
  slug: bank-australia-banking-account-balances-api
- baseURL: https://public.cdr.bankaust.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: Bank Australia Banking Account Direct Debits API
  slug: bank-australia-banking-account-direct-debits-api
- baseURL: https://public.cdr.bankaust.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: Bank Australia Banking Account Scheduled Payments API
  slug: bank-australia-banking-account-scheduled-payments-api
- baseURL: https://public.cdr.bankaust.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: Bank Australia Banking Account Transactions API
  slug: bank-australia-banking-account-transactions-api
- baseURL: https://public.cdr.bankaust.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Account endpoints
  name: Bank Australia Banking Accounts API
  slug: bank-australia-banking-accounts-api
- baseURL: https://public.cdr.bankaust.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Payee endpoints
  name: Bank Australia Banking Payees API
  slug: bank-australia-banking-payees-api
- baseURL: https://public.cdr.bankaust.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: Bank Australia Banking Products API
  slug: bank-australia-banking-products-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-bank-australia-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-bank-australia-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-bank-australia-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-bank-australia-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-bank-australia-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-bank-australia-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-bank-australia-banking-products-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bankaust.com.au/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/bank-australia/capabilities/bank-australia-capability-edges.yml
  title: Bank Australia Business Capability Map
  type: CapabilityMap
  url: capabilities/bank-australia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bank-australia/agentic-access/bank-australia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-australia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bank-australia/security/bank-australia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-australia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankaust.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.bankaust.com.au/support/open-banking/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bankaust.com.au/support/open-banking
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/bankaust
- group: company
  title: ''
  type: Blog
  url: https://www.bankaust.com.au/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankaust.com.au/support/website-security-and-privacy-statement
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankaust.com.au/support/disclosures
- group: operate
  title: ''
  type: Support
  url: https://www.bankaust.com.au/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.bankaust.com.au/status
- group: auth
  href: https://artifacts.apis.io/bank-australia/authentication/bank-australia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-australia-authentication.yml
- group: design
  href: https://artifacts.apis.io/bank-australia/conventions/bank-australia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bank-australia-conventions.yml
- group: design
  href: https://artifacts.apis.io/bank-australia/conformance/bank-australia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-australia-conformance.yml
- group: design
  href: https://artifacts.apis.io/bank-australia/errors/bank-australia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bank-australia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bank-australia/lifecycle/bank-australia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bank-australia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bank-australia/lifecycle/bank-australia-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bank-australia-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/bank-australia/mcp/bank-australia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bank-australia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bank-australia/llms/bank-australia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bank-australia-llms.txt
- group: agent
  href: https://artifacts.apis.io/bank-australia/skills/bank-australia-lookup-banking-products.md
  title: ''
  type: AgentSkill
  url: skills/bank-australia-lookup-banking-products.md
- group: design
  href: https://artifacts.apis.io/bank-australia/data-model/bank-australia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bank-australia-data-model.yml
- group: other
  href: https://artifacts.apis.io/bank-australia/overlays/bank-australia-cds-banking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-australia-cds-banking-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/bank-australia/terms/bank-australia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bank-australia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bank-australia/privacy/bank-australia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bank-australia-privacy-policy.yml
created: '2026-07-20'
description: 'Bank Australia is a customer-owned (mutual) bank headquartered in Collingwood, Victoria, tracing its origins to the 1957 CSIRO Co-operative Credit Society and formed through the merger of more than 70 credit unions and co-operatives (via mecu and bankmecu) before adopting the Bank Australia name in 2015. As an APRA-regulated authorised deposit-taking institution (ADI) and a certified B Corporation, it is owned by its customers rather than shareholders and is known for responsible, fossil-fuel-free lending. Under Australia''s Consumer Data Right (CDR / Open Banking), Bank Australia operates as a data holder: it exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the Data Standards Body (DSB) Consumer Data Standards, and offers accredited-recipient consumer data sharing to eligible customers through its app and internet banking.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-australia.png
layout: provider
modified: '2026-10-06'
name: Bank Australia
nav: Providers
network: true
overview: 'Bank Australia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The Bank Australia catalog on APIs.io includes 1 Spectral governance ruleset.


  Bank Australia''s developer surface includes documentation, engineering blog, support, authentication, and 22 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Bank Australia API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: bank-australia-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.4
      score: 28.2
      weight: 0.15
    base: 44.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.22
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.2
    contract_governance: 31.8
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
  previous_composite: 45.2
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
    score: 28.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bank-australia/bank-australia-2026-07-21T114657.png
security:
- kind: authentication
  name: Bank Australia Authentication
  slug: bank-australia-authentication
  summary_line: none/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Bank Australia Domain Security
  slug: bank-australia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Bank Australia banking products
  slug: bank-australia-lookup-banking-products
  url: https://artifacts.apis.io/bank-australia/skills/bank-australia-lookup-banking-products.md
slug: bank-australia
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Mutual Bank
website: https://www.bankaust.com.au/
---
