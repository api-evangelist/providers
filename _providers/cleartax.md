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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Generate, cancel, and retrieve GST e-invoices (IRN) and e-waybills, including government IRP/NIC-compatible endpoints, DSC PDF signing, and bulk operations.
  name: Clear E-Invoicing & E-Waybill API
  slug: clear-e-invoicing-e-waybill-api
- description: ASP/GSP GST filing API for uploading documents and filing G1-G9 returns via Clear's GST Suvidha Provider integration.
  name: Clear GST 2.0 API
  slug: clear-gst-20-api
- description: Document ingestion APIs for sale and purchase documents via file upload (pre-signed URL) with access-token authentication and ingestion-status tracking.
  name: Clear Finance Cloud (CFC) API
  slug: clear-finance-cloud-cfc-api
- description: 'Input Tax Credit (ITC) reconciliation API: upload purchase documents, trigger the Max ITC workflow, and fetch reconciliation results.'
  name: Clear Max ITC API
  slug: clear-max-itc-api
- description: Create sale and non-sale documents, download document PDFs, and retrieve document details for invoicing workflows.
  name: Clear Invoicing API
  slug: clear-invoicing-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://cleartax.in
- group: auth
  href: https://artifacts.apis.io/cleartax/security/cleartax-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cleartax-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cleartax/well-known/cleartax-security.txt
  title: ''
  type: Security
  url: well-known/cleartax-security.txt
- group: auth
  href: https://artifacts.apis.io/cleartax/security/cleartax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleartax-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cleartax.in/cleartax-docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cleartax.in/cleartax-docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cleartax.in/cleartax-docs/e-invoicing-api/e-invoicing-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cleartax.in/cleartax-docs/max-itc-api/getting-started-with-max-itc-api
- group: operate
  title: ''
  type: Support
  url: https://www.clear.in/s/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ClearTax
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clear.in/s/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.clear.in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clear.in/meta/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clear.in/meta/privacy
- group: build
  title: ''
  type: Postman
  url: https://docs.cleartax.in/cleartax-docs/max-itc-api/max-itc-api-reference/max-itc-apis/postman-collection
- group: agent
  href: https://artifacts.apis.io/cleartax/llms/cleartax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleartax-llms.txt
- group: agent
  href: https://artifacts.apis.io/cleartax/well-known/cleartax-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleartax-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cleartax/well-known/cleartax-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cleartax-security.txt
- group: auth
  href: https://artifacts.apis.io/cleartax/authentication/cleartax-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleartax-authentication.yml
- group: start
  href: https://artifacts.apis.io/cleartax/sandbox/cleartax-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cleartax-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cleartax/conventions/cleartax-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleartax-conventions.yml
- group: design
  href: https://artifacts.apis.io/cleartax/lifecycle/cleartax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleartax-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleartax/errors/cleartax-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleartax-error-codes.yml
- group: commercial
  href: https://artifacts.apis.io/cleartax/terms/cleartax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleartax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleartax/privacy/cleartax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleartax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleartax/eligibility/cleartax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleartax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleartax/ai-preferences/cleartax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleartax-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleartax/data-license/cleartax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleartax-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cleartax/clickhouse-agent-skills
created: '2026-07-17'
description: Cleartax (operating as Clear, clear.in) is an Indian fintech and financial-compliance automation platform that provides tax, GST, and e-invoicing software for individuals, tax professionals, and over 4,000 enterprises. Clear exposes a suite of developer APIs through its documentation portal at docs.cleartax.in, including the Clear Finance Cloud (CFC) ingestion APIs, the GST 2.0 / GSP filing API, the Max ITC input-tax-credit reconciliation API, the GLS API, the E-Invoicing and E-Waybill APIs (with government IRP/NIC-compatible endpoints and DSC signing), the Invoicing API, and KSA (Saudi Arabia) e-invoicing APIs. APIs authenticate with a client secret exchanged for an access token and run against production (api.clear.in) and sandbox (api-sandbox.clear.in) hosts.
image: https://github.com/ClearTax.png
layout: provider
modified: '2026-09-16'
name: Cleartax
nav: Providers
network: true
overview: 'Cleartax is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, GST, E-Invoicing, and Compliance.


  Cleartax''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 22 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 13.3
      score: 26.3
      weight: 0.15
    base: 34.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 71.4
    discoverability: 78.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 36.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleartax/cleartax-2026-07-25T205549.png
security:
- kind: authentication
  name: Cleartax Authentication
  slug: cleartax-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Cleartax Domain Security
  slug: cleartax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cleartax Vulnerability Disclosure
  slug: cleartax-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cleartax
tags:
- Company
- Tax
- GST
- E-Invoicing
- Compliance
- Fintech
- Accounting
- India
- Financial Automation
- Government
website: https://cleartax.in
---
