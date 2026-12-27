---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bank of Melbourne Agentic Access
  operation_count: 19
  slug: bank-of-melbourne-agentic-access
  summary_line: 19 operations
api_count: 5
apis:
- baseURL: https://digital-api.bankofmelbourne.com.au/cds-au/v1/banking/products
  baseurl_source: declared
  description: PUBLIC, unauthenticated Consumer Data Right (CDR) Product Reference Data API exposing Bank of Melbourne's banking products (term deposits, credit and charge cards, personal loans, residential mortgage
  name: Bank of Melbourne CDR Product Reference Data API
  slug: bank-of-melbourne-cdr-product-reference-data-api
- baseURL: https://digital-api.bankofmelbourne.com.au/cds-au/v1/banking/accounts
  baseurl_source: declared
  description: CONSUMER-AUTHORIZED Consumer Data Right (CDR) Accounts & Balances surface of the shared DSB Banking API that Bank of Melbourne implements as an accredited CDR data holder on shared Westpac Group infra
  name: Bank of Melbourne CDR Accounts & Balances API
  slug: bank-of-melbourne-cdr-accounts-balances-api
- baseURL: https://digital-api.bankofmelbourne.com.au/cds-au/v1/banking/accounts
  baseurl_source: declared
  description: CONSUMER-AUTHORIZED Consumer Data Right (CDR) Transactions surface of the shared DSB Banking API implemented by Bank of Melbourne as an accredited CDR data holder. Access requires an Accredited Data R
  name: Bank of Melbourne CDR Transactions API
  slug: bank-of-melbourne-cdr-transactions-api
- baseURL: https://digital-api.bankofmelbourne.com.au/cds-au/v1/banking
  baseurl_source: declared
  description: CONSUMER-AUTHORIZED Consumer Data Right (CDR) Direct Debits and Scheduled Payments surface of the shared DSB Banking API implemented by Bank of Melbourne as an accredited CDR data holder. Access requi
  name: Bank of Melbourne CDR Direct Debits & Scheduled Payments API
  slug: bank-of-melbourne-cdr-direct-debits-scheduled-payments-api
- baseURL: https://digital-api.bankofmelbourne.com.au/cds-au/v1/banking/payees
  baseurl_source: declared
  description: CONSUMER-AUTHORIZED Consumer Data Right (CDR) Payees surface of the shared DSB Banking API implemented by Bank of Melbourne as an accredited CDR data holder. Access requires an Accredited Data Recipie
  name: Bank of Melbourne CDR Payees API
  slug: bank-of-melbourne-cdr-payees-api
artifact_total: 11
collections:
- collection_type: open
  name: CDR Banking API
  slug: open-bank-of-melbourne-cds-banking-products
common:
- group: other
  href: https://artifacts.apis.io/bank-of-melbourne/capabilities/bank-of-melbourne-capability-edges.yml
  title: Bank of Melbourne Business Capability Map
  type: CapabilityMap
  url: capabilities/bank-of-melbourne-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-melbourne/agentic-access/bank-of-melbourne-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bank-of-melbourne-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-melbourne/security/bank-of-melbourne-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bank-of-melbourne-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bank-of-melbourne/security/bank-of-melbourne-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bank-of-melbourne-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bankofmelbourne.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bankofmelbourne.com.au/online-services/open-banking
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bankofmelbourne.com.au/help/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bankofmelbourne.com.au/privacy/privacy-statement
- group: auth
  title: ''
  type: Security
  url: https://www.bankofmelbourne.com.au/online-services/security-centre
- group: auth
  href: https://artifacts.apis.io/bank-of-melbourne/authentication/bank-of-melbourne-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bank-of-melbourne-authentication.yml
- group: design
  href: https://artifacts.apis.io/bank-of-melbourne/conventions/bank-of-melbourne-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bank-of-melbourne-conventions.yml
- group: design
  href: https://artifacts.apis.io/bank-of-melbourne/errors/bank-of-melbourne-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bank-of-melbourne-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bank-of-melbourne/lifecycle/bank-of-melbourne-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bank-of-melbourne-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bank-of-melbourne/lifecycle/bank-of-melbourne-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bank-of-melbourne-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bank-of-melbourne/conformance/bank-of-melbourne-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bank-of-melbourne-conformance.yml
- group: design
  href: https://artifacts.apis.io/bank-of-melbourne/data-model/bank-of-melbourne-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bank-of-melbourne-data-model.yml
- group: other
  href: https://artifacts.apis.io/bank-of-melbourne/overlays/bank-of-melbourne-cds-banking-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bank-of-melbourne-cds-banking-products-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bank-of-melbourne/mcp/bank-of-melbourne-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bank-of-melbourne-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bank-of-melbourne/skills/bank-of-melbourne-browse-products.md
  title: ''
  type: AgentSkill
  url: skills/bank-of-melbourne-browse-products.md
- group: agent
  href: https://artifacts.apis.io/bank-of-melbourne/llms/bank-of-melbourne-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bank-of-melbourne-llms.txt
- group: commercial
  href: https://artifacts.apis.io/bank-of-melbourne/terms/bank-of-melbourne-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bank-of-melbourne-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bank-of-melbourne/privacy/bank-of-melbourne-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bank-of-melbourne-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bank-of-melbourne/eligibility/bank-of-melbourne-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bank-of-melbourne-eligibility.yml
created: '2026-07-20'
description: Bank of Melbourne is a Victorian retail and business banking brand operated by Westpac Banking Corporation (ASX code WBC) as part of the Westpac Group. The original Bank of Melbourne was acquired by Westpac in 1997 and the brand was relaunched in 2011; today it operates under the St.George Bank banking authority within Westpac and is NOT a customer-owned mutual - it is a division of a publicly listed, APRA-regulated authorised deposit-taking institution (ADI). As an accredited Consumer Data Right (CDR) data holder, Bank of Melbourne exposes a public, unauthenticated Product Reference Data (PRD) API that conforms to the Australian Consumer Data Standards, confirmed live on shared Westpac Group infrastructure at digital-api.bankofmelbourne.com.au. Consumer data sharing runs through the regulated CDR / Accredited Data Recipient (ADR) model using OAuth2 / OpenID Connect (FAPI) authorization; the bank does not run a broader third-party developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bank-of-melbourne.png
layout: provider
modified: '2026-07-21'
name: Bank of Melbourne
nav: Providers
network: true
overview: 'Bank of Melbourne is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including CDR Product Reference Data API, CDR Accounts & Balances API, CDR Transactions API, and 2 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  Bank of Melbourne''s developer surface includes documentation, authentication, and 21 more developer resources.'
random_paper: 4
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 20.4
      score: 32.0
      weight: 0.15
    base: 34.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.7
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.5
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 29.7
    discoverability: 78.6
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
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
screenshot: https://apis.io/screenshots/bank-of-melbourne/bank-of-melbourne-2026-07-21T114702.png
security:
- kind: authentication
  name: Bank of Melbourne Authentication
  slug: bank-of-melbourne-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Bank of Melbourne Domain Security
  slug: bank-of-melbourne-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bank of Melbourne Vulnerability Disclosure
  slug: bank-of-melbourne-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: Browse Bank of Melbourne banking products
  slug: bank-of-melbourne-browse-products
  url: https://artifacts.apis.io/bank-of-melbourne/skills/bank-of-melbourne-browse-products.md
slug: bank-of-melbourne
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
- Westpac Group
website: https://www.bankofmelbourne.com.au/
---
