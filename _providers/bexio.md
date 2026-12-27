---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: bexio Agentic Access
  operation_count: 32
  slug: bexio-agentic-access
  summary_line: 32 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Accounting API from bexio — 4 operation(s) for accounting.
  name: bexio Accounting API
  slug: bexio-accounting-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Banking API from bexio — 1 operation(s) for banking.
  name: bexio Banking API
  slug: bexio-banking-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Contacts API from bexio — 2 operation(s) for contacts.
  name: bexio Contacts API
  slug: bexio-contacts-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Files API from bexio — 1 operation(s) for files.
  name: bexio Files API
  slug: bexio-files-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Items API from bexio — 1 operation(s) for items.
  name: bexio Items API
  slug: bexio-items-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Payroll API from bexio — 2 operation(s) for payroll.
  name: bexio Payroll API
  slug: bexio-payroll-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Projects API from bexio — 2 operation(s) for projects.
  name: bexio Projects API
  slug: bexio-projects-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Purchase API from bexio — 2 operation(s) for purchase.
  name: bexio Purchase API
  slug: bexio-purchase-api
- baseURL: https://api.bexio.com/2.0
  baseurl_source: declared
  description: The Sales Orders API from bexio — 5 operation(s) for sales orders.
  name: bexio Sales Orders API
  slug: bexio-sales-orders-api
artifact_total: 41
collections:
- collection_type: postman
  name: bexio Accounting API
  slug: postman-bexio-accounting-api
- collection_type: postman
  name: bexio Accounting Banking API
  slug: postman-bexio-banking-api
- collection_type: postman
  name: bexio Accounting Contacts API
  slug: postman-bexio-contacts-api
- collection_type: postman
  name: bexio Accounting Files API
  slug: postman-bexio-files-api
- collection_type: postman
  name: bexio Accounting Items API
  slug: postman-bexio-items-api
- collection_type: postman
  name: bexio Accounting Payroll API
  slug: postman-bexio-payroll-api
- collection_type: postman
  name: bexio Accounting Projects API
  slug: postman-bexio-projects-api
- collection_type: postman
  name: bexio Accounting Purchase API
  slug: postman-bexio-purchase-api
- collection_type: postman
  name: bexio Accounting Sales Orders API
  slug: postman-bexio-sales-orders-api
- collection_type: open
  name: bexio Accounting API
  slug: open-bexio-accounting-api
- collection_type: open
  name: bexio Accounting Banking API
  slug: open-bexio-banking-api
- collection_type: open
  name: bexio Accounting Contacts API
  slug: open-bexio-contacts-api
- collection_type: open
  name: bexio Accounting Files API
  slug: open-bexio-files-api
- collection_type: open
  name: bexio Accounting Items API
  slug: open-bexio-items-api
- collection_type: open
  name: bexio Accounting Payroll API
  slug: open-bexio-payroll-api
- collection_type: open
  name: bexio Accounting Projects API
  slug: open-bexio-projects-api
- collection_type: open
  name: bexio Accounting Purchase API
  slug: open-bexio-purchase-api
- collection_type: open
  name: bexio Accounting Sales Orders API
  slug: open-bexio-sales-orders-api
common:
- group: other
  href: https://artifacts.apis.io/bexio/capabilities/bexio-capability-edges.yml
  title: bexio Business Capability Map
  type: CapabilityMap
  url: capabilities/bexio-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bexio/overview
- group: agent
  href: https://artifacts.apis.io/bexio/agentic-access/bexio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bexio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bexio/security/bexio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bexio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bexio/security/bexio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bexio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bexio/security/bexio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bexio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bexio/authentication/bexio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bexio-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bexiocom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bexio-ag
- group: company
  title: ''
  type: Website
  url: https://www.bexio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bexio.com/
- group: commercial
  href: https://artifacts.apis.io/bexio/plans/bexio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bexio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bexio/rate-limits/bexio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bexio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bexio/finops/bexio-finops.yml
  title: ''
  type: FinOps
  url: finops/bexio-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bexio.com/en-CH/blog
- group: agent
  href: https://artifacts.apis.io/bexio/well-known/bexio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bexio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bexio/well-known/bexio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bexio-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.bexio.com/en-CH/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.bexio.com/en-CH/security
- group: auth
  href: https://artifacts.apis.io/bexio/scopes/bexio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bexio-scopes.yml
- group: build
  href: https://artifacts.apis.io/bexio/packages/bexio-packages.yml
  title: ''
  type: Packages
  url: packages/bexio-packages.yml
- group: agent
  href: https://artifacts.apis.io/bexio/mcp/bexio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bexio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bexio/llms/bexio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bexio-llms.txt
- group: other
  href: https://artifacts.apis.io/bexio/overlays/bexio-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bexio-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/bexio/conformance/bexio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bexio-conformance.yml
- group: design
  href: https://artifacts.apis.io/bexio/errors/bexio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bexio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bexio/lifecycle/bexio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bexio-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://bexio.statuspage.io
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.bexio.com/
- group: operate
  href: https://artifacts.apis.io/bexio/changelog/bexio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bexio-changelog.yml
- group: design
  href: https://artifacts.apis.io/bexio/conventions/bexio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bexio-conventions.yml
- group: design
  href: https://artifacts.apis.io/bexio/data-model/bexio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bexio-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bexio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/bexio/collections/bexio.postman_collection.json
  title: ''
  type: Postman
  url: collections/bexio.postman_collection.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bexio.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bexio.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bexio.com/en-CH/quickstart-guide
- group: operate
  title: ''
  type: Support
  url: https://help.bexio.com/s/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bexio.com/en-CH/packages-and-prices
- group: start
  title: ''
  type: SignUp
  url: https://www.bexio.com/en-CH/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bexio.com/en-CH/policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bexio.com/en-CH/policies/privacy-policy
- group: other
  href: https://artifacts.apis.io/bexio/privacy/bexio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bexio-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/bexio/deprecation/bexio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/bexio-deprecation-policy.yml
created: '2026-07-17'
description: bexio is a Swiss cloud business-management platform for SMBs and self-employed, covering accounting, invoicing (incl. Swiss QR-bill), contacts, sales orders, projects and time tracking, banking, purchasing, and payroll. The bexio REST API at api.bexio.com/2.0 exposes these modules over HTTPS with JSON, secured by OAuth 2.0 (OpenID Connect) or Personal Access Tokens.
finops:
- has_sources: true
  method: generated
  name: bexio Finops
  primary_unit: ''
  service_category: Business Application Software
  slug: bexio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bexio.png
layout: provider
mcp_servers:
- description: ''
  name: bexio MCP Server
  slug: bexio-mcp-yml
modified: '2026-07-17'
name: bexio
nav: Providers
network: true
overview: 'bexio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounting API, Banking API, Contacts API, and 6 more. Tagged areas include Accounting, ERP, Invoicing, Small Business, and Switzerland.


  The bexio catalog on APIs.io includes 1 Spectral governance ruleset.


  bexio''s developer surface includes authentication, documentation, engineering blog, changelog, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: bexio Plans Pricing
  plan_count: 5
  slug: bexio-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: bexio Rate Limits
  slug: bexio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: bexio API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: bexio-rules
scopes:
- name: bexio Scopes
  scope_count: 71
  slug: bexio-scopes
  summary_line: 71 scopes
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.2
  coverage:
    artifact_dirs: 36
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 1.1
    developer_ergonomics: 49.4
    discoverability: 65.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: third-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bexio/bexio-2026-07-25T202828.png
security:
- kind: authentication
  name: bexio Authentication
  slug: bexio-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: bexio Domain Security
  slug: bexio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: bexio Vulnerability Disclosure
  slug: bexio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: bexio Trust Center
  slug: bexio-trust-center
  summary_line: ISO 27001, Swiss FADP (revDSG), GDPR
skill_count: 3
skills:
- name: Create a contact and issue an invoice
  slug: bexio-create-contact-and-invoice
  url: https://artifacts.apis.io/bexio/skills/bexio-create-contact-and-invoice.md
- name: Log billable time against a project
  slug: bexio-log-project-time
  url: https://artifacts.apis.io/bexio/skills/bexio-log-project-time.md
- name: Maintain the items/products catalog
  slug: bexio-manage-items-catalog
  url: https://artifacts.apis.io/bexio/skills/bexio-manage-items-catalog.md
slug: bexio
tags:
- Accounting
- ERP
- Invoicing
- Small Business
- Switzerland
website: https://www.bexio.com/
---
