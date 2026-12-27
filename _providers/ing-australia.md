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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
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
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ING Australia Agentic Access
  operation_count: 19
  slug: ing-australia-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://id.ob.ing.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: ING Australia Banking Account Balances API
  slug: ing-australia-banking-account-balances-api
- baseURL: https://id.ob.ing.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: ING Australia Banking Account Direct Debits API
  slug: ing-australia-banking-account-direct-debits-api
- baseURL: https://id.ob.ing.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: ING Australia Banking Account Scheduled Payments API
  slug: ing-australia-banking-account-scheduled-payments-api
- baseURL: https://id.ob.ing.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: ING Australia Banking Account Transactions API
  slug: ing-australia-banking-account-transactions-api
- baseURL: https://id.ob.ing.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: ING Australia Banking Accounts API
  slug: ing-australia-banking-accounts-api
- baseURL: https://id.ob.ing.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: ING Australia Banking Payees API
  slug: ing-australia-banking-payees-api
- baseURL: https://id.ob.ing.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: ING Australia Banking Products API
  slug: ing-australia-banking-products-api
artifact_total: 21
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-ing-australia-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-ing-australia-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-ing-australia-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-ing-australia-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-ing-australia-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-ing-australia-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-ing-australia-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/ing-australia/capabilities/ing-australia-capability-edges.yml
  title: ING Australia Business Capability Map
  type: CapabilityMap
  url: capabilities/ing-australia-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ing-australia/agentic-access/ing-australia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ing-australia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ing-australia/security/ing-australia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ing-australia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ing-australia/authentication/ing-australia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ing-australia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ing-australia/scopes/ing-australia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ing-australia-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ing-australia/well-known/ing-australia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ing-australia-well-known.yml
- group: design
  href: https://artifacts.apis.io/ing-australia/conformance/ing-australia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ing-australia-conformance.yml
- group: design
  href: https://artifacts.apis.io/ing-australia/errors/ing-australia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ing-australia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ing-australia/conventions/ing-australia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ing-australia-conventions.yml
- group: design
  href: https://artifacts.apis.io/ing-australia/lifecycle/ing-australia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ing-australia-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#future-dated-obligations
- group: design
  href: https://artifacts.apis.io/ing-australia/data-model/ing-australia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ing-australia-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ing-australia/mcp/ing-australia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ing-australia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ing-australia/llms/ing-australia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ing-australia-llms.txt
- group: other
  href: https://artifacts.apis.io/ing-australia/overlays/ing-australia-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ing-australia-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ing-australia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.ing.com.au/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ing.com.au/open-banking.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.ing.com.au/pdf/CDR-policy.pdf
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: operate
  title: ''
  type: Support
  url: mailto:cdrenquiry@ing.com.au
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ing.com.au/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ing.com.au/legal.html
- group: commercial
  href: https://artifacts.apis.io/ing-australia/terms/ing-australia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ing-australia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ing-australia/privacy/ing-australia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ing-australia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ing-australia/eligibility/ing-australia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ing-australia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ing-australia/data-license/ing-australia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ing-australia-data-license.yml
created: '2026-07-20'
description: ING Australia is the retail banking division of ING Bank (Australia) Limited (ABN 24 000 893 292), a wholly owned subsidiary of the Dutch multinational ING Groep N.V. headquartered in Amsterdam. Launched in 1999 as ING Direct and rebranded to ING in 2017, it is a branchless, digital-first direct bank offering everyday transaction and savings accounts, home loans, superannuation, and insurance to Australian consumers. It is not a customer-owned mutual; it is a foreign-owned Authorised Deposit-taking Institution (ADI) regulated by APRA and ASIC. As an active ADI, ING is an accredited data holder under Australia's Consumer Data Right (CDR / Open Banking) and exposes the mandatory public, unauthenticated Product Reference Data (PRD) API conforming to the Consumer Data Standards (CDS). Authenticated consumer-data sharing follows the CDR ecosystem model (OAuth2 / OIDC FAPI profile via accredited data recipients); ING does not operate a broad, self-serve public developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ing-australia.png
layout: provider
modified: '2026-07-21'
name: ING Australia
nav: Providers
network: true
overview: 'ING Australia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 4 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The ING Australia catalog on APIs.io includes 1 Spectral governance ruleset.


  ING Australia''s developer surface includes authentication, getting-started guide, documentation, API reference, support, and 22 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ING Australia API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 2
  slug: ing-australia-rules
scopes:
- name: ING Australia Scopes
  scope_count: 10
  slug: ing-australia-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 20.4
      score: 35.0
      weight: 0.15
    base: 45.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.98
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 60.9
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 48.0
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
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ing-australia/ing-australia-2026-07-21T114732.png
security:
- kind: authentication
  name: ING Australia Authentication
  slug: ing-australia-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 3 schemes
- kind: domain-security
  name: ING Australia Domain Security
  slug: ing-australia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Read ING Australia account data via CDR consumer data sharing
  slug: ing-australia-consumer-data-sharing
  url: https://artifacts.apis.io/ing-australia/skills/ing-australia-consumer-data-sharing.md
- name: List ING Australia banking products (public CDR PRD)
  slug: ing-australia-list-products
  url: https://artifacts.apis.io/ing-australia/skills/ing-australia-list-products.md
slug: ing-australia
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
website: https://www.ing.com.au/
---
