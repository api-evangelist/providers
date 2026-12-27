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
  name: HSBC Bank Australia Agentic Access
  operation_count: 19
  slug: hsbc-australia-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: HSBC Group's global developer portal (develop.hsbc.com) documents commercial / corporate-banking APIs available to HSBC's business and corporate clients, alongside Open Banking APIs for non-Australian
  name: HSBC Developer Portal - Commercial APIs (HSBC Group, partner-gated)
  slug: hsbc-developer-portal-commercial-apis
- baseURL: https://public.ob.hsbc.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Balance endpoints
  name: HSBC Bank Australia Banking Account Balances API
  slug: hsbc-australia-banking-account-balances-api
- baseURL: https://public.ob.hsbc.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Direct Debit endpoints
  name: HSBC Bank Australia Banking Account Direct Debits API
  slug: hsbc-australia-banking-account-direct-debits-api
- baseURL: https://public.ob.hsbc.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Scheduled Payment endpoints
  name: HSBC Bank Australia Banking Account Scheduled Payments API
  slug: hsbc-australia-banking-account-scheduled-payments-api
- baseURL: https://public.ob.hsbc.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account Transaction endpoints
  name: HSBC Bank Australia Banking Account Transactions API
  slug: hsbc-australia-banking-account-transactions-api
- baseURL: https://public.ob.hsbc.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Account endpoints
  name: HSBC Bank Australia Banking Accounts API
  slug: hsbc-australia-banking-accounts-api
- baseURL: https://public.ob.hsbc.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Payee endpoints
  name: HSBC Bank Australia Banking Payees API
  slug: hsbc-australia-banking-payees-api
- baseURL: https://public.ob.hsbc.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: Banking Product endpoints
  name: HSBC Bank Australia Banking Products API
  slug: hsbc-australia-banking-products-api
arazzos:
- description: Browse the HSBC Bank Australia public Consumer Data Right Product Reference Data catalog, then fetch the full detail of the first product returned. Both operations are public and unauthenticated on th
  name: HSBC Australia CDR - Browse Products
  slug: hsbc-australia-browse-products
artifact_total: 23
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-hsbc-australia-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-hsbc-australia-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-hsbc-australia-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-hsbc-australia-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-hsbc-australia-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-hsbc-australia-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-hsbc-australia-banking-products-api
common:
- group: other
  href: https://artifacts.apis.io/hsbc-australia/capabilities/hsbc-australia-capability-edges.yml
  title: HSBC Bank Australia Business Capability Map
  type: CapabilityMap
  url: capabilities/hsbc-australia-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hsbc-australia/overlays/hsbc-australia-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hsbc-australia-cds-banking-products-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/hsbc-australia/security/hsbc-australia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hsbc-australia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hsbc.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://develop.hsbc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hsbc.com.au/help/open-banking/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hsbc.com.au/help/open-banking/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hsbc.com.au/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hsbc.com.au/legal/consumer-data-right-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hsbc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hsbc
- group: operate
  title: ''
  type: Support
  url: mailto:openbankingsupport@hsbc.com
- group: agent
  href: https://artifacts.apis.io/hsbc-australia/well-known/hsbc-australia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hsbc-australia-well-known.yml
- group: other
  href: https://artifacts.apis.io/hsbc-australia/well-known/hsbc-australia-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/hsbc-australia-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/hsbc-australia/authentication/hsbc-australia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hsbc-australia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hsbc-australia/scopes/hsbc-australia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hsbc-australia-scopes.yml
- group: design
  href: https://artifacts.apis.io/hsbc-australia/conformance/hsbc-australia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hsbc-australia-conformance.yml
- group: design
  href: https://artifacts.apis.io/hsbc-australia/errors/hsbc-australia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hsbc-australia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hsbc-australia/lifecycle/hsbc-australia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hsbc-australia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hsbc-australia/conventions/hsbc-australia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hsbc-australia-conventions.yml
- group: agent
  href: https://artifacts.apis.io/hsbc-australia/mcp/hsbc-australia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hsbc-australia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hsbc-australia/llms/hsbc-australia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hsbc-australia-llms.txt
- group: design
  href: https://artifacts.apis.io/hsbc-australia/data-model/hsbc-australia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hsbc-australia-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hsbc-australia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hsbc-australia/arazzo/hsbc-australia-browse-products.yml
  title: Browse Products and Get Detail
  type: Arazzo
  url: arazzo/hsbc-australia-browse-products.yml
- group: agent
  href: https://artifacts.apis.io/hsbc-australia/agentic-access/hsbc-australia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hsbc-australia-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hsbc-australia/terms/hsbc-australia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hsbc-australia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hsbc-australia/privacy/hsbc-australia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hsbc-australia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hsbc-australia/eligibility/hsbc-australia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hsbc-australia-eligibility.yml
created: '2026-07-20'
description: HSBC Bank Australia Limited is the Australian banking subsidiary of the global HSBC Group (HSBC Holdings plc), operating as an Authorised Deposit-taking Institution (ADI) regulated by APRA and ASIC. It is a wholly owned, shareholder-owned bank (not a customer-owned mutual) offering home loans, everyday and savings accounts, credit cards, term deposits, and business and international banking across Australia. As a designated data holder under Australia's Consumer Data Right (CDR / Open Banking), HSBC Australia exposes a public, unauthenticated Product Reference Data (PRD) API plus the full authenticated CDR Banking surface - accounts, balances, transactions, direct debits, scheduled payments, and payees - conforming to the DSB Consumer Data Standards CDR Banking API (v1.36.0). The public product endpoints are on https://public.ob.hsbc.com.au/cds-au/v1 and the consumer-authorized endpoints on the MTLS host https://mtls.ob.hsbc.com.au/cds-au/v1, accessible only to Accredited Data
  Recipients under the CDR ADR model. HSBC is presently a data holder only and is not accredited to receive third-party banking data. Beyond the Australian CDR surface, HSBC Group operates a global developer portal at develop.hsbc.com covering commercial/corporate banking APIs and non-Australian Open Banking markets.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hsbc-australia.png
layout: provider
modified: '2026-07-21'
name: HSBC Bank Australia
nav: Providers
network: true
overview: 'HSBC Bank Australia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Banking Account Balances API, Banking Account Direct Debits API, Banking Account Scheduled Payments API, and 5 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Data Right.


  The HSBC Bank Australia catalog on APIs.io includes 1 Spectral governance ruleset.


  HSBC Bank Australia''s developer surface includes documentation, getting-started guide, support, authentication, and 25 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: HSBC Bank Australia API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: hsbc-australia-rules
scopes:
- name: HSBC Bank Australia Scopes
  scope_count: 10
  slug: hsbc-australia-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 20.4
      score: 34.1
      weight: 0.15
    base: 45.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.83
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.5
    contract_governance: 31.8
    contract_quality: 49.5
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 47.8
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
screenshot: https://apis.io/screenshots/hsbc-australia/hsbc-australia-2026-07-21T114727.png
security:
- kind: authentication
  name: HSBC Bank Australia Authentication
  slug: hsbc-australia-authentication
  summary_line: none/openIdConnect/oauth2/mutualTLS · 3 schemes
- kind: domain-security
  name: HSBC Bank Australia Domain Security
  slug: hsbc-australia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Browse HSBC Australia banking products
  slug: hsbc-australia-browse-products
  url: https://artifacts.apis.io/hsbc-australia/skills/hsbc-australia-browse-products.md
- name: Get HSBC Australia product detail
  slug: hsbc-australia-product-detail
  url: https://artifacts.apis.io/hsbc-australia/skills/hsbc-australia-product-detail.md
slug: hsbc-australia
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Data Right
- Consumer Banking
- Australia
- Product Reference Data
website: https://www.hsbc.com.au/
---
