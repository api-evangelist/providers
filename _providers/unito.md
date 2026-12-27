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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Unito Agentic Access
  operation_count: 6
  slug: unito-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.unito.io
  baseurl_source: declared
  description: The Reports API from Unito — 1 operation(s) for reports.
  name: Unito Reports API
  phrasing_intents:
  - id: getEmbedsByEmbedIdReportsByReportType
    intent: Get a usage report for an embed
    question: How much usage has each flow in my embed had?
  phrasing_ops: 1
  slug: unito-reports-api
- baseURL: https://api.unito.io
  baseurl_source: declared
  description: The Server API from Unito — 2 operation(s) for server.
  name: Unito Server API
  phrasing_intents:
  - id: getHealthReady
    intent: Check whether the service is ready to serve
    question: Is the service ready to accept requests right now?
  - id: getHealthAlive
    intent: Check whether the service is responsive
    question: Is the service up and responding?
  phrasing_ops: 2
  slug: unito-server-api
- baseURL: https://api.unito.io
  baseurl_source: declared
  description: The Workspaces API from Unito — 2 operation(s) for workspaces.
  name: Unito Workspaces API
  phrasing_intents:
  - id: getEmbedsByEmbedIdWorkspaces
    intent: List workspaces for an embed
    question: Which workspaces are connected to my embed?
  - id: getEmbedsByEmbedIdWorkspacesByExternalWorkspaceId
    intent: Get a workspace for an embed
    question: How do I look up one workspace connected to my embed?
  - id: putEmbedsByEmbedIdWorkspacesByExternalWorkspaceId
    intent: Create or replace a workspace for an embed
    question: How do I create a workspace for an embed before any user accesses it?
  phrasing_ops: 3
  slug: unito-workspaces-api
artifact_total: 16
asyncapis:
- description: ''
  name: Unito Connector Webhooks
  slug: unito-connector-webhooks
collections:
- collection_type: open
  name: Unito Embed Reports API
  slug: open-unito-reports-api
- collection_type: open
  name: Unito Embed Reports Server API
  slug: open-unito-server-api
- collection_type: open
  name: Unito Embed Reports Workspaces API
  slug: open-unito-workspaces-api
common:
- group: commercial
  href: https://artifacts.apis.io/unito/plans/unito-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unito-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://unito.io/blog/feed/
- group: other
  href: https://artifacts.apis.io/unito/overlays/unito-embeds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unito-embeds-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unito/agentic-access/unito-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unito-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unito/security/unito-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unito-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unito/security/unito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unito-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unito/authentication/unito-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unito-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://unito.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.unito.io/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.unito.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.unito.io/embeds/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.unito.io/docs/intro/
- group: operate
  title: ''
  type: Support
  url: https://guide.unito.io/en/
- group: company
  title: ''
  type: Blog
  url: https://unito.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unitoio
- group: commercial
  title: ''
  type: Pricing
  url: https://unito.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.unito.io/#/signup
- group: start
  title: ''
  type: Login
  url: https://app.unito.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unito.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unito.io/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://unito.io/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://unitoio.statuspage.io/
- group: build
  href: https://artifacts.apis.io/unito/packages/unito-packages.yml
  title: ''
  type: Packages
  url: packages/unito-packages.yml
- group: build
  href: https://artifacts.apis.io/unito/packages/unito-packages.yml
  title: ''
  type: SDKs
  url: packages/unito-packages.yml
- group: agent
  href: https://artifacts.apis.io/unito/well-known/unito-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unito-well-known.yml
- group: agent
  href: https://artifacts.apis.io/unito/mcp/unito-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unito-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unito/llms/unito-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unito-llms.txt
- group: design
  href: https://artifacts.apis.io/unito/conformance/unito-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unito-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://unito.io/security/
- group: design
  href: https://artifacts.apis.io/unito/errors/unito-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unito-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unito/lifecycle/unito-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unito-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/unito/sandbox/unito-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unito-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unito/conventions/unito-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unito-conventions.yml
- group: build
  href: https://artifacts.apis.io/unito/cli/unito-cli.yml
  title: ''
  type: CLI
  url: cli/unito-cli.yml
- group: design
  href: https://artifacts.apis.io/unito/components/unito-components.yml
  title: ''
  type: Components
  url: components/unito-components.yml
- group: design
  href: https://artifacts.apis.io/unito/data-model/unito-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unito-data-model.yml
- group: design
  href: https://artifacts.apis.io/unito/asyncapi/unito-connector-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unito-connector-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/unito/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/unito/terms/unito-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unito-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unito/privacy/unito-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unito-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unito/compliance/unito-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unito-compliance.yml
- group: other
  href: https://artifacts.apis.io/unito/eligibility/unito-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unito-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unito/data-license/unito-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unito-data-license.yml
created: '2026-07-17'
description: Unito is a two-way sync and integration platform that keeps work items in sync across 60+ SaaS tools such as Asana, Jira, Trello, GitHub, Azure DevOps, ServiceNow, Salesforce, and Smartsheet, with no-code field mappings and rules. For developers Unito offers a Connector Developer Platform (TypeScript SDK + CLI for building two-way sync connectors), an embeddable Sync Embed iframe, and the Unito Embed API - a REST API for embedding partners to manage workspaces and pull flow and workspace usage reports. Unito is SOC 2 Type 2 certified and based in Montreal, Canada.
finops:
- has_sources: true
  method: derived
  name: Unito Finops
  primary_unit: ''
  service_category: ''
  slug: unito-finops
  template: true
image: https://avatars.githubusercontent.com/u/13460182
layout: provider
modified: '2026-10-06'
name: Unito
nav: Providers
network: true
overview: 'Unito publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Reports API, Server API, and Workspaces API. Tagged areas include Integration, Two-Way Sync, Workflow Automation, Project Management, and Collaboration.


  The Unito catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Unito''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Unito Plans Pricing
  plan_count: 2
  slug: unito-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Unito API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: unito-rules
score:
  band: strong
  composite: 59.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.83
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 77.7
    contract_governance: 31.8
    contract_quality: 53.6
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/unito/unito-2026-08-17T082614.png
security:
- kind: authentication
  name: Unito Authentication
  slug: unito-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unito Domain Security
  slug: unito-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Unito Trust Center
  slug: unito-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 2
skills:
- name: Pull Unito embed usage reports
  slug: unito-embed-usage-reporting
  url: https://artifacts.apis.io/unito/skills/unito-embed-usage-reporting.md
- name: Manage Unito embed workspaces
  slug: unito-manage-embed-workspaces
  url: https://artifacts.apis.io/unito/skills/unito-manage-embed-workspaces.md
slug: unito
tags:
- Integration
- Two-Way Sync
- Workflow Automation
- Project Management
- Collaboration
- Embedded Integrations
- Software-as-a-Service
website: https://unito.io
---
