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
  band_gated_from: agent-native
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
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Personio Agentic Access
  operation_count: 9
  slug: personio-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- description: Next-generation REST API with OAuth 2.0 Client Credentials Grant authentication. Token endpoint POST /v2/auth/token returns access tokens used as Bearer credentials on subsequent calls.
  name: Personio Public API v2
  slug: public-api-v2
- baseURL: https://api.personio.de/v1
  baseurl_source: declared
  description: Manage absence periods.
  name: Personio Absence Periods API
  phrasing_intents:
  - id: listAbsencePeriods
    intent: List absence periods
    question: Which absence periods have been recorded for my employees?
  - id: createAbsencePeriod
    intent: Record an absence period
    question: How do I record a vacation or sick leave period for an employee?
  phrasing_ops: 2
  slug: personio-absence-periods-api
- baseURL: https://api.personio.de/v1
  baseurl_source: declared
  description: OAuth 2.0 token exchange.
  name: Personio Auth API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an access token for the API
    question: How do I get a bearer token to call the Personio API?
  phrasing_ops: 1
  slug: personio-auth-api
- baseURL: https://api.personio.de/v1
  baseurl_source: declared
  description: Manage person (employee) records.
  name: Personio Persons API
  phrasing_intents:
  - id: listPersons
    intent: List employees
    question: Who are the employees in my company?
  - id: createPerson
    intent: Add an employee
    question: How do I add a new employee to Personio?
  - id: patchPerson
    intent: Update an employee
    question: How do I change an existing employee's details?
  phrasing_ops: 3
  slug: personio-persons-api
- baseURL: https://api.personio.de/v1
  baseurl_source: declared
  description: Read project definitions.
  name: Personio Projects API
  phrasing_intents:
  - id: listProjects
    intent: List configured projects
    question: What projects are set up in our Personio account?
  phrasing_ops: 1
  slug: personio-projects-api
- baseURL: https://api.personio.de/v1
  baseurl_source: declared
  description: Manage event webhook subscriptions.
  name: Personio Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Subscribe a URL to Personio events
    question: How do I get Personio event payloads sent to my own server?
  - id: deleteWebhook
    intent: Unsubscribe a webhook
    question: How do I stop event payloads going to a webhook URL?
  phrasing_ops: 2
  slug: personio-webhooks-api
artifact_total: 29
collections:
- collection_type: open
  name: Personio Public API v2 Absence Periods API
  slug: open-personio-absence-periods-api
- collection_type: open
  name: Personio Public API v2 Absence Periods Auth API
  slug: open-personio-auth-api
- collection_type: open
  name: Personio Public API v2 Absence Periods Persons API
  slug: open-personio-persons-api
- collection_type: open
  name: Personio Public API v2 Absence Periods Projects API
  slug: open-personio-projects-api
- collection_type: open
  name: Personio Public API v2 Absence Periods Webhooks API
  slug: open-personio-webhooks-api
- collection_type: open
  name: Personio Public API v2
  slug: open-personio
common:
- group: design
  href: https://artifacts.apis.io/personio/rules/personio-rules.yml
  title: ''
  type: Spectral
  url: rules/personio-rules.yml
- group: design
  href: https://artifacts.apis.io/personio/json-ld/personio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/personio-context.jsonld
- group: design
  href: https://artifacts.apis.io/personio/vocabulary/personio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/personio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/personio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/personio/data-model/personio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/personio-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.personio.com/
- group: design
  href: https://artifacts.apis.io/personio/errors/personio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/personio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/personio/conformance/personio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/personio-conformance.yml
- group: other
  href: https://artifacts.apis.io/personio/overlays/personio-absence-periods-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/personio-absence-periods-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/personio/llms/personio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/personio-llms.txt
- group: agent
  href: https://artifacts.apis.io/personio/mcp/personio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/personio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/personio/well-known/personio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/personio-well-known.yml
- group: other
  href: https://artifacts.apis.io/personio/hosts/personio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/personio-hosts.yml
- group: build
  href: https://artifacts.apis.io/personio/integrations/personio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/personio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/personio/vendors/personio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/personio-vendors.yml
- group: build
  href: https://artifacts.apis.io/personio/packages/personio-packages.yml
  title: ''
  type: SDKs
  url: packages/personio-packages.yml
- group: build
  href: https://artifacts.apis.io/personio/packages/personio-packages.yml
  title: ''
  type: Packages
  url: packages/personio-packages.yml
- group: other
  href: https://artifacts.apis.io/personio/capabilities/personio-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/personio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/personio/agentic-access/personio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/personio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/personio/security/personio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/personio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/personio/security/personio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/personio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/personio/authentication/personio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/personio-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/personio
- group: company
  title: ''
  type: Website
  url: https://www.personio.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.personio.de/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.personio.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.personio.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/personio
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.personio.de/llms.txt
coverage:
  checked: '2026-12-10'
  detail: Documentation is served via a JavaScript-rendered ReadMe site, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developer.personio.de/docs/getting-started-with-the-personio-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-11'
description: Personio is a European HR management and recruiting platform serving small and mid-sized businesses with a unified HRIS covering employee records, absence management, time tracking, payroll preparation, performance, and applicant tracking. The platform is headquartered in Munich and is widely adopted across Germany, Austria, Switzerland, the UK, the Netherlands, and Spain. Personio exposes a Public API at api.personio.de that supports Bearer token authentication via Client ID/Secret (v1 token endpoint and v2 OAuth 2.0 client credentials flow), with webhooks now available for Person entity events.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/personio.png
json_schemas:
- name: AbsencePeriod
  property_count: 5
  slug: personio-absence-period
- name: PersonCreate
  property_count: 4
  slug: personio-person-create
- name: PersonList
  property_count: 2
  slug: personio-person-list
- name: Person
  property_count: 4
  slug: personio-person
- name: Project
  property_count: 3
  slug: personio-project
- name: WebhookCreate
  property_count: 2
  slug: personio-webhook-create
- name: Webhook
  property_count: 3
  slug: personio-webhook
jsonld:
- class_count: 6
  name: Personio Context
  property_count: 15
  slug: personio-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.personio.de over HTTP.
  name: Personio MCP Server
  slug: personio
modified: '2026-05-11'
name: Personio
nav: Providers
network: true
overview: 'Personio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Absence Periods API, Auth API, Persons API, and 3 more. Tagged areas include Human Resources, HRIS, Recruiting, Applicant Tracking, and Absence Management.


  The Personio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Personio''s developer surface includes authentication, documentation, pricing, signup flow, and 25 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Personio API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 1
  slug: personio-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 18.8
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.76
  coverage:
    artifact_dirs: 28
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.4
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 35.5
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 31.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/personio/personio-2026-06-20T191622.png
security:
- kind: authentication
  name: Personio Authentication
  slug: personio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Personio Domain Security
  slug: personio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Personio Trust Center
  slug: personio-trust-center
  summary_line: ISO 27001, ISO 27017, GDPR
skill_count: 3
skills:
- name: personio-absence-periods-list-create
  slug: personio-absence-periods-list-create
- name: personio-create-and-delete-webhook
  slug: personio-create-and-delete-webhook
- name: personio-create-person
  slug: personio-create-person
slug: personio
tags:
- Human Resources
- HRIS
- Recruiting
- Applicant Tracking
- Absence Management
- Time Tracking
- Europe HR
website: https://www.personio.com
---
