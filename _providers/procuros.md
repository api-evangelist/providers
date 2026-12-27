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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Procuros Agentic Access
  operation_count: 8
  slug: procuros-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.procuros.io/v2
  baseurl_source: declared
  description: The All Transactions API from Procuros — 2 operation(s) for all transactions.
  name: Procuros All Transactions API
  slug: procuros-all-transactions-api
- baseURL: https://api.procuros.io/v2
  baseurl_source: declared
  description: The Incoming Transactions API from Procuros — 3 operation(s) for incoming transactions.
  name: Procuros Incoming Transactions API
  slug: procuros-incoming-transactions-api
- baseURL: https://api.procuros.io/v2
  baseurl_source: declared
  description: The Misc API from Procuros — 1 operation(s) for misc.
  name: Procuros Misc API
  slug: procuros-misc-api
- baseURL: https://api.procuros.io/v2
  baseurl_source: declared
  description: The Outgoing Transactions API from Procuros — 2 operation(s) for outgoing transactions.
  name: Procuros Outgoing Transactions API
  slug: procuros-outgoing-transactions-api
artifact_total: 14
collections:
- collection_type: open
  name: Procuros All Transactions API
  slug: open-procuros-all-transactions-api
- collection_type: open
  name: Procuros All Transactions Incoming Transactions API
  slug: open-procuros-incoming-transactions-api
- collection_type: open
  name: Procuros All Transactions Misc API
  slug: open-procuros-misc-api
- collection_type: open
  name: Procuros All Transactions Outgoing Transactions API
  slug: open-procuros-outgoing-transactions-api
common:
- group: other
  href: https://artifacts.apis.io/procuros/overlays/procuros-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/procuros-v2-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.procuros.io/en/api/v2/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.procuros.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.procuros.io/en/api/v2/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.procuros.io/en/api/v2/quick-start
- group: start
  title: ''
  type: Login
  url: https://portal.procuros.io/login
- group: company
  title: ''
  type: Blog
  url: https://procuros.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/procuros
- group: commercial
  title: ''
  type: TermsOfService
  url: https://procuros.io/saas-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://procuros.io/data-processing
- group: auth
  href: https://artifacts.apis.io/procuros/authentication/procuros-authentication.yml
  title: ''
  type: Authentication
  url: authentication/procuros-authentication.yml
- group: agent
  href: https://artifacts.apis.io/procuros/agentic-access/procuros-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/procuros-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/procuros/security/procuros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procuros-domain-security.yml
- group: design
  href: https://artifacts.apis.io/procuros/errors/procuros-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/procuros-problem-types.yml
- group: design
  href: https://artifacts.apis.io/procuros/conventions/procuros-conventions.yml
  title: ''
  type: Conventions
  url: conventions/procuros-conventions.yml
- group: design
  href: https://artifacts.apis.io/procuros/lifecycle/procuros-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/procuros-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/procuros/changelog/procuros-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/procuros-changelog.yml
- group: start
  href: https://artifacts.apis.io/procuros/sandbox/procuros-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/procuros-sandbox.yml
- group: design
  href: https://artifacts.apis.io/procuros/conformance/procuros-conformance.yml
  title: ''
  type: Conformance
  url: conformance/procuros-conformance.yml
- group: design
  href: https://artifacts.apis.io/procuros/data-model/procuros-data-model.yml
  title: ''
  type: DataModel
  url: data-model/procuros-data-model.yml
- group: agent
  href: https://artifacts.apis.io/procuros/mcp/procuros-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/procuros-mcp.yml
- group: agent
  href: https://artifacts.apis.io/procuros/llms/procuros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/procuros-llms.txt
- group: agent
  href: https://artifacts.apis.io/procuros/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://procuros.io/
- group: commercial
  href: https://artifacts.apis.io/procuros/terms/procuros-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/procuros-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/procuros/privacy/procuros-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/procuros-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/procuros/eligibility/procuros-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/procuros-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/procuros/data-license/procuros-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/procuros-data-license.yml
created: '2026-07-17'
description: Procuros is a Hamburg-based B2B digital trade platform that connects suppliers with retailers and logistics partners through automated document exchange. A single connection lets trading partners exchange orders, order responses, invoices, credit notes, shipping notices, dispatch instructions, product catalogs and more — whether the partner runs EDI (AS2, SFTP, X.400), PDFs, or Excel. Procuros offers ERP connectors (SAP, Microsoft Business Central, Oracle, Odoo, Weclapp, Xentral, JTL), an AI-powered Order Agent for PDF/email orders, e-invoicing compliance (ZUGFeRD, X-Rechnung, PEPPOL), logistics automation and payment reconciliation. Its REST API v2 lets integrators list incoming transactions, send outgoing transactions, mark documents processed, and report errors — backed by an OpenAPI 3.0.3 spec, cursor pagination, Bearer-token auth, and a staging environment. Backed by Creandum and Point Nine.
image: https://github.com/procuros.png
layout: provider
modified: '2026-07-20'
name: Procuros
nav: Providers
network: true
overview: 'Procuros publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including All Transactions API, Incoming Transactions API, Misc API, and 1 more. Tagged areas include Company, Software-as-a-Service, EDI, E-Invoicing, and Supply Chain.


  The Procuros catalog on APIs.io includes 1 Spectral governance ruleset.


  Procuros'' developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, changelog, sandbox, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Procuros API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 3
  slug: procuros-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.74
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 45.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/procuros/procuros-2026-08-17T081343.png
security:
- kind: authentication
  name: Procuros Authentication
  slug: procuros-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Procuros Domain Security
  slug: procuros-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Process incoming transactions
  slug: procuros-process-incoming
  url: https://artifacts.apis.io/procuros/skills/procuros-process-incoming.md
- name: Send a transaction to a trade partner
  slug: procuros-send-transaction
  url: https://artifacts.apis.io/procuros/skills/procuros-send-transaction.md
slug: procuros
tags:
- Company
- Software-as-a-Service
- EDI
- E-Invoicing
- Supply Chain
- Procurement
- B2B Integration
- Logistics
- ERP Integration
website: https://procuros.io/
---
