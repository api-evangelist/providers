---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Candis Agentic Access
  operation_count: 16
  slug: candis-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.candis.io
  baseurl_source: declared
  description: 'Import/update master data: general ledger accounts, cost dimensions, additional delivery costs.'
  name: Candis Core Data API
  slug: candis-core-data-api
- baseURL: https://api.candis.io
  baseurl_source: declared
  description: Export approved invoices and postings to accounting/ERP systems.
  name: Candis Exports API
  slug: candis-exports-api
- baseURL: https://api.candis.io
  baseurl_source: declared
  description: Read and update invoice metadata.
  name: Candis Invoices API
  slug: candis-invoices-api
- baseURL: https://api.candis.io
  baseurl_source: declared
  description: The Organizations API from Candis — 1 operation(s) for organizations.
  name: Candis Organizations API
  slug: candis-organizations-api
- baseURL: https://api.candis.io
  baseurl_source: declared
  description: Read purchase request data.
  name: Candis Purchase Requests API
  slug: candis-purchase-requests-api
- baseURL: https://api.candis.io
  baseurl_source: declared
  description: The Reimbursements API from Candis — 1 operation(s) for reimbursements.
  name: Candis Reimbursements API
  slug: candis-reimbursements-api
artifact_total: 22
collections:
- collection_type: open
  name: Candis Core Data API
  slug: open-candis-core-data-api
- collection_type: open
  name: Candis Core Data Exports API
  slug: open-candis-exports-api
- collection_type: open
  name: Candis Core Data Invoices API
  slug: open-candis-invoices-api
- collection_type: open
  name: Candis Core Data Organizations API
  slug: open-candis-organizations-api
- collection_type: open
  name: Candis Core Data Purchase Requests API
  slug: open-candis-purchase-requests-api
- collection_type: open
  name: Candis Core Data Reimbursements API
  slug: open-candis-reimbursements-api
common:
- group: build
  href: https://artifacts.apis.io/candis/packages/candis-packages.yml
  title: ''
  type: SDKs
  url: packages/candis-packages.yml
- group: build
  href: https://artifacts.apis.io/candis/packages/candis-packages.yml
  title: ''
  type: Packages
  url: packages/candis-packages.yml
- group: agent
  href: https://artifacts.apis.io/candis/agentic-access/candis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/candis-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/candis/plans/candis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/candis-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/candis/rules/candis-rules.yml
  title: ''
  type: Spectral
  url: rules/candis-rules.yml
- group: design
  href: https://artifacts.apis.io/candis/vocabulary/candis-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/candis-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/candis/errors/candis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/candis-problem-types.yml
- group: other
  href: https://artifacts.apis.io/candis/hosts/candis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/candis-hosts.yml
- group: build
  href: https://artifacts.apis.io/candis/integrations/candis-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/candis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/candis/vendors/candis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/candis-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.candis.io/en/legal-notice
- group: other
  href: https://artifacts.apis.io/candis/capabilities/candis-capability-edges.yml
  title: Candis Business Capability Map
  type: CapabilityMap
  url: capabilities/candis-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.candis.io/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.candis.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.candis.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.candis.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.candis.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.candis.io/en/blog
- group: operate
  title: ''
  type: Support
  url: https://hilfe.candis.io/en
- group: start
  title: ''
  type: Login
  url: https://my.candis.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.candis.io/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CandisIO
- group: operate
  title: ''
  type: StatusPage
  url: https://status.candis.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.candis.io/changelog
- group: operate
  href: https://artifacts.apis.io/candis/changelog/candis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/candis-changelog.yml
- group: docs
  href: https://artifacts.apis.io/candis/openapi/_original/candis-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/candis-openapi.json
- group: agent
  href: https://artifacts.apis.io/candis/mcp/candis-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/candis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/candis/llms/candis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/candis-llms.txt
- group: auth
  href: https://artifacts.apis.io/candis/authentication/candis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/candis-authentication.yml
- group: auth
  href: https://artifacts.apis.io/candis/scopes/candis-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/candis-scopes.yml
- group: agent
  href: https://artifacts.apis.io/candis/well-known/candis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/candis-well-known.yml
- group: design
  href: https://artifacts.apis.io/candis/conventions/candis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/candis-conventions.yml
- group: design
  href: https://artifacts.apis.io/candis/conventions/candis-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/candis-conventions.yml
- group: operate
  href: https://artifacts.apis.io/candis/rate-limits/candis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/candis-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/candis/lifecycle/candis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/candis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/candis/errors/candis-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/candis-error-codes.yml
- group: design
  href: https://artifacts.apis.io/candis/conformance/candis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/candis-conformance.yml
- group: design
  href: https://artifacts.apis.io/candis/data-model/candis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/candis-data-model.yml
- group: auth
  href: https://artifacts.apis.io/candis/security/candis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/candis-domain-security.yml
- group: other
  href: https://artifacts.apis.io/candis/overlays/candis-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/candis-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/candis/skills/candis-export-approved-invoices.md
  title: ''
  type: AgentSkill
  url: skills/candis-export-approved-invoices.md
- group: agent
  href: https://artifacts.apis.io/candis/skills/candis-import-core-data.md
  title: ''
  type: AgentSkill
  url: skills/candis-import-core-data.md
- group: other
  href: https://artifacts.apis.io/candis/privacy/candis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/candis-privacy-policy.yml
coverage:
  checked: '2026-12-14'
  detail: Access to the API requires authentication, evidenced by 403 on the MCP endpoint and 429 rate limits on the developer portal.
  evidence:
  - status: 403
    url: https://hilfe.candis.io/mcp
  - status: 429
    url: https://developer.candis.io/
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Candis is a Berlin-based fintech (founded 2015) offering an AI-driven financial process automation and accounts-payable platform for SMEs. It captures incoming invoices, reads invoice data via OCR (business partner, amount, date, IBAN), routes them through approval workflows, and exports approved postings to accounting systems and ERPs. As a licensed DATEV interface partner it also integrates with Sage and Wolters Kluwer, and supports three-way matching of invoices against purchase orders and goods receipts. Candis exposes a public REST API (developer.candis.io) with an Export API, Core Data API, and read-only Invoice, Reimbursement Item, and Purchase Request Data APIs, secured with OAuth2/OIDC and fronted by an official MCP server.
image: https://assets.my.candis.io/open_graph/CANDIS-UI.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at developer.candis.io over HTTP; 5 tools listed.
  name: Candis MCP Server
  slug: candis
modified: '2026-07-18'
name: Candis
nav: Providers
network: true
overview: 'Candis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Core Data API, Exports API, Invoices API, and 3 more. Tagged areas include Company, Fintech, Accounts Payable, Spend Management, and Invoice Management.


  The Candis catalog on APIs.io includes 1 Spectral governance ruleset.


  Candis'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 36 more developer resources.'
plans:
- name: Candis Plans Pricing
  plan_count: 3
  slug: candis-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Candis Rate Limits
  slug: candis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Candis API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: candis-rules
scopes:
- name: Candis Scopes
  scope_count: 13
  slug: candis-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 61.6
    catalog_earned_first_party: 8.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 54.9
    contract_governance: 35.6
    contract_quality: 61.5
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/candis/candis-2026-07-25T204341.png
security:
- kind: authentication
  name: Candis Authentication
  slug: candis-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Candis Domain Security
  slug: candis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: export-approved-invoices-and-download-the-files
  slug: candis-export-approved-invoices
  url: https://artifacts.apis.io/candis/skills/candis-export-approved-invoices.md
- name: import-and-update-master-core-data-idempotent-upsert
  slug: candis-import-core-data
  url: https://artifacts.apis.io/candis/skills/candis-import-core-data.md
slug: candis
tags:
- Company
- Fintech
- Accounts Payable
- Spend Management
- Invoice Management
- Financial Process Automation
- Accounting
- DATEV
- OCR
- Germany
website: https://www.candis.io/en
---
