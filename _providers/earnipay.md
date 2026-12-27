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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 3
  name: Earnipay Agentic Access
  operation_count: 69
  slug: earnipay-agentic-access
  summary_line: 69 operations · 49 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: The App API from Earnipay — 1 operation(s) for app.
  name: Earnipay App API
  slug: earnipay-app-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: Third-party APP provider integration (Taxly) for FIRS submission
  name: Earnipay APP Provider API
  slug: earnipay-app-provider-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: User authentication and authorization endpoints
  name: Earnipay Authentication API
  slug: earnipay-authentication-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: The Bank API from Earnipay — 2 operation(s) for bank.
  name: Earnipay Bank API
  slug: earnipay-bank-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: Business profile management and FIRS configuration
  name: Earnipay Business API
  slug: earnipay-business-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: Customer management for invoicing
  name: Earnipay Customers API
  slug: earnipay-customers-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: Invoice creation, management, and FIRS validation
  name: Earnipay Invoices API
  slug: earnipay-invoices-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: Generate FIRS-compliant Invoice Reference Numbers
  name: Earnipay IRN Generator API
  slug: earnipay-irn-generator-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: The Payment Details API from Earnipay — 2 operation(s) for payment details.
  name: Earnipay Payment Details API
  slug: earnipay-payment-details-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: The Products API from Earnipay — 2 operation(s) for products.
  name: Earnipay Products API
  slug: earnipay-products-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: Generate FIRS-compliant encrypted QR codes for invoices
  name: Earnipay QR Code Generator API
  slug: earnipay-qr-code-generator-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: Team member and invitation management
  name: Earnipay Team API
  slug: earnipay-team-api
- baseURL: https://e-invoicing.earnipay.com/v1
  baseurl_source: declared
  description: User profile management
  name: Earnipay Users API
  slug: earnipay-users-api
artifact_total: 32
collections:
- collection_type: open
  name: Earnipay Invoicing App API
  slug: open-earnipay-app-api
- collection_type: open
  name: Earnipay Invoicing App APP Provider API
  slug: open-earnipay-app-provider-api
- collection_type: open
  name: Earnipay Invoicing App Authentication API
  slug: open-earnipay-authentication-api
- collection_type: open
  name: Earnipay Invoicing App Bank API
  slug: open-earnipay-bank-api
- collection_type: open
  name: Earnipay Invoicing App Business API
  slug: open-earnipay-business-api
- collection_type: open
  name: Earnipay Invoicing App Customers API
  slug: open-earnipay-customers-api
- collection_type: open
  name: Earnipay Invoicing App Invoices API
  slug: open-earnipay-invoices-api
- collection_type: open
  name: Earnipay Invoicing App IRN Generator API
  slug: open-earnipay-irn-generator-api
- collection_type: open
  name: Earnipay Invoicing App Payment Details API
  slug: open-earnipay-payment-details-api
- collection_type: open
  name: Earnipay Invoicing App Products API
  slug: open-earnipay-products-api
- collection_type: open
  name: Earnipay Invoicing App QR Code Generator API
  slug: open-earnipay-qr-code-generator-api
- collection_type: open
  name: Earnipay Invoicing App Team API
  slug: open-earnipay-team-api
- collection_type: open
  name: Earnipay Invoicing App Users API
  slug: open-earnipay-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.earnipay.com/blog/
- group: other
  href: https://artifacts.apis.io/earnipay/capabilities/earnipay-capability-edges.yml
  title: Earnipay Business Capability Map
  type: CapabilityMap
  url: capabilities/earnipay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/earnipay/agentic-access/earnipay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/earnipay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/earnipay/security/earnipay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earnipay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/earnipay/authentication/earnipay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/earnipay-authentication.yml
- group: agent
  href: https://artifacts.apis.io/earnipay/mcp/earnipay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/earnipay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/earnipay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/earnipay/errors/earnipay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/earnipay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/earnipay/conventions/earnipay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/earnipay-conventions.yml
- group: design
  href: https://artifacts.apis.io/earnipay/lifecycle/earnipay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/earnipay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/earnipay/conformance/earnipay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/earnipay-conformance.yml
- group: design
  href: https://artifacts.apis.io/earnipay/data-model/earnipay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/earnipay-data-model.yml
- group: other
  href: https://artifacts.apis.io/earnipay/overlays/earnipay-e-invoicing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/earnipay-e-invoicing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/earnipay/llms/earnipay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earnipay-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.earnipay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.earnipay.com/docs/e-invoice
- group: docs
  title: ''
  type: APIReference
  url: https://e-invoicing.earnipay.com/api/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.earnipay.com/docs/e-invoice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Earnipay
- group: company
  title: ''
  type: Website
  url: https://earnipay.com/
created: '2026-07-17'
description: Earnipay is a Nigerian fintech that operates an NRS/FIRS-compliant e-invoicing platform for businesses. As an accredited Nigeria Revenue Service (NRS) and NITDA systems integrator, Earnipay lets developers programmatically create businesses, manage customers and products, generate FIRS-compliant invoices with IRN (Invoice Reference Number) and QR codes, and submit them to the tax authority through an Access Point Provider (APP) connection. The public Earnipay Invoicing API is an OpenAPI 3.0.0 REST service covering authentication, businesses, customers, products, payment details, invoices, IRN and QR generation, bank lookup/verification, and team management. It authenticates with JWT bearer tokens for user-facing flows and an X-API-Key header for third-party integrations. Added to the API Evangelist network as a portfolio company of Canaan Partners.
image: https://earnipay-api-storage-prod.s3.eu-west-1.amazonaws.com/business-documents/business-img-others.png
layout: provider
modified: '2026-10-06'
name: Earnipay
nav: Providers
network: true
overview: 'Earnipay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including App API, APP Provider API, Authentication API, and 10 more. Tagged areas include Company, E-Invoicing, Invoicing, FIRS, and NRS.


  The Earnipay catalog on APIs.io includes 1 Spectral governance ruleset.


  Earnipay''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, and 15 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Earnipay API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 4
  slug: earnipay-rules
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 49.6
    developer_ergonomics: 22.7
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 25.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/earnipay/earnipay-2026-07-25T212700.png
security:
- kind: authentication
  name: Earnipay Authentication
  slug: earnipay-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Earnipay Domain Security
  slug: earnipay-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Create and submit a FIRS-compliant invoice
  slug: earnipay-create-and-submit-invoice
  url: https://artifacts.apis.io/earnipay/skills/earnipay-create-and-submit-invoice.md
- name: Onboard a business for FIRS e-invoicing
  slug: earnipay-onboard-business
  url: https://artifacts.apis.io/earnipay/skills/earnipay-onboard-business.md
slug: earnipay
tags:
- Company
- E-Invoicing
- Invoicing
- FIRS
- NRS
- Tax
- Compliance
- Fintech
- Nigeria
- Payments
- Financial Services
website: https://earnipay.com/
---
