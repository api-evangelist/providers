---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Frappe Agentic Access
  operation_count: 10
  slug: frappe-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 2
apis:
- baseURL_template: https://{site}
  baseurl_source: spec_template
  description: The Method API from Frappe — 4 operation(s) for method.
  name: Frappe Method API
  phrasing_intents:
  - id: login
    intent: Log in to the Frappe site
    question: How do I authenticate to the Frappe site with a username and password?
  - id: getLoggedUser
    intent: Get the logged-in user
    question: Who am I logged in as on the Frappe site?
  - id: uploadFile
    intent: Upload a file to the site
    question: How do I upload a file to the Frappe site?
  - id: callMethodGet
    intent: Call a whitelisted read-only method
    question: Can I run a whitelisted Python method that only reads data?
  - id: callMethodPost
    intent: Call a whitelisted state-changing method
    question: How do I run a whitelisted Python method that changes data?
  phrasing_ops: 5
  slug: frappe-method-api
- baseURL_template: https://{site}
  baseurl_source: spec_template
  description: The Resource API from Frappe — 2 operation(s) for resource.
  name: Frappe Resource API
  phrasing_intents:
  - id: listDocuments
    intent: List documents of a DocType
    question: How do I list all Sales Invoices in Frappe?
  - id: createDocument
    intent: Create a document of a DocType
    question: How do I create a new Sales Invoice?
  - id: getDocument
    intent: Read a document by name
    question: How do I fetch one Sales Invoice by its name?
  - id: updateDocument
    intent: Update a document
    question: How do I edit an existing Sales Invoice?
  - id: deleteDocument
    intent: Delete a document
    question: How do I delete a Sales Invoice?
  phrasing_ops: 5
  slug: frappe-resource-api
artifact_total: 14
collections:
- collection_type: open
  name: Frappe Framework REST Method API
  slug: open-frappe-method-api
- collection_type: open
  name: Frappe Framework REST Method Resource API
  slug: open-frappe-resource-api
- collection_type: open
  name: Frappe Framework REST API
  slug: open-frappe
common:
- group: commercial
  href: https://artifacts.apis.io/frappe/plans/frappe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frappe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/frappe/rate-limits/frappe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/frappe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/frappe/finops/frappe-finops.yml
  title: ''
  type: FinOps
  url: finops/frappe-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/frappe/frappe/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/frappe/frappe/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/frappe/frappe/blob/develop/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/frappe/frappe/blob/develop/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/frappe/frappe/blob/develop/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/frappe/frappe/blob/develop/LICENSE
- group: agent
  href: https://artifacts.apis.io/frappe/agentic-access/frappe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frappe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/frappe/security/frappe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/frappe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/frappe/security/frappe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frappe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/frappe/authentication/frappe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frappe-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/frappe-technologies
- group: company
  title: ''
  type: Website
  url: https://frappe.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.frappe.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/frappe
- group: build
  title: Frappe Framework
  type: SourceCode
  url: https://github.com/frappe/frappe
- group: build
  title: ERPNext
  type: SourceCode
  url: https://github.com/frappe/erpnext
- group: build
  title: ''
  type: Integrations
  url: https://frappe.io/partners
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/frappe/mcp
- group: company
  title: ''
  type: Blog
  url: https://frappe.io/rss.xml
- group: commercial
  href: https://artifacts.apis.io/frappe/data-license/frappe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frappe-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/frappe/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/frappe/crm
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/frappe/builder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/frappe/frappe-ui
created: '2025-02-06'
description: Frappe is a fully featured, low-code web framework written in Python and JavaScript that powers ERPNext, the open-source ERP for accounting, inventory, payroll, and operations. The Frappe REST API auto-exposes every DocType for CRUD plus whitelisted Python method calls.
finops:
- has_sources: false
  method: generated
  name: Frappe Finops
  primary_unit: request
  service_category: API
  slug: frappe-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frappe.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Frappe
nav: Providers
network: true
overview: 'Frappe is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Method API and Resource API. Tagged areas include Open Source, ERP, Accounting, Inventory, and Payroll.


  The Frappe catalog on APIs.io includes 1 Spectral governance ruleset.


  Frappe''s developer surface includes authentication, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: Frappe Plans Pricing
  plan_count: 3
  slug: frappe-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Frappe Rate Limits
  slug: frappe-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Frappe — rest rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: frappe-rest-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 18.8
      score: 20.0
      weight: 0.15
    - against: base
      contribution: 6.84
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.89
  coverage:
    artifact_dirs: 17
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 52.0
    developer_ergonomics: 29.5
    discoverability: 63.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 37.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frappe/frappe-2026-06-20T181510.png
security:
- kind: authentication
  name: Frappe Authentication
  slug: frappe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Frappe Domain Security
  slug: frappe-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Frappe Vulnerability Disclosure
  slug: frappe-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: frappe
tags:
- Open Source
- ERP
- Accounting
- Inventory
- Payroll
- Low-Code
website: https://frappe.io/
---
