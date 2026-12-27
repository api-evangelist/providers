---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Public API of the Digital Enterprise Suite — 129 operations across 30 resource groups covering modeling places and their content, model promotion change requests, execution environments and deploy
  name: Trisotech Digital Enterprise Suite Public API
  slug: public-api
- description: 'Every service published to the Trisotech Service Library gets its own REST endpoint and its own generated OpenAPI document, built from that service''s inputs, outputs and characteristics. The endpoint '
  name: Trisotech Automation (Service Execution) API
  slug: automation-api
- description: 'A read-only SPARQL 1.1 endpoint over the Digital Enterprise Graph, the RDF projection of every model in a modeling place. One graph exists per place, named http://trisotech.com/graph/1.0/graph#<place '
  name: Trisotech Digital Enterprise Graph SPARQL API
  slug: graph-sparql
artifact_total: 17
asyncapis:
- description: ''
  name: Trisotech Events
  slug: trisotech-events
common:
- group: company
  title: ''
  type: Website
  url: https://www.trisotech.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.trisotech.com/help/des/system-integration/system-integration.html
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.trisotech.com/help/
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.trisotech.com/help/des/system-integration/rest-api-documentation.html
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.trisotech.com/help/des/system-integration/rest-api.html
- group: operate
  title: ''
  type: Support
  url: https://www.trisotech.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.trisotech.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.trisotech.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Trisotech
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trisotech.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.trisotech.com/trials/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trisotech.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trisotech.com/privacy-statement/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.trisotech.com/status/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.trisotech.com/release-notes/
- group: auth
  title: ''
  type: Security
  url: https://www.trisotech.com/security/
- group: auth
  href: https://artifacts.apis.io/trisotech/conformance/trisotech-conformance.yml
  title: ''
  type: Compliance
  url: conformance/trisotech-conformance.yml
- group: auth
  href: https://artifacts.apis.io/trisotech/security/trisotech-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trisotech-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trisotech/security/trisotech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trisotech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trisotech/security/trisotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trisotech-domain-security.yml
- group: design
  href: https://artifacts.apis.io/trisotech/conformance/trisotech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trisotech-conformance.yml
- group: design
  href: https://artifacts.apis.io/trisotech/lifecycle/trisotech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trisotech-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/trisotech/changelog/trisotech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trisotech-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/trisotech/plans/trisotech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trisotech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trisotech/rate-limits/trisotech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trisotech-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/trisotech/authentication/trisotech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trisotech-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trisotech/scopes/trisotech-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trisotech-scopes.yml
- group: design
  href: https://artifacts.apis.io/trisotech/errors/trisotech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trisotech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trisotech/conventions/trisotech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trisotech-conventions.yml
- group: start
  href: https://artifacts.apis.io/trisotech/sandbox/trisotech-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trisotech-sandbox.yml
- group: build
  href: https://artifacts.apis.io/trisotech/packages/trisotech-packages.yml
  title: ''
  type: Packages
  url: packages/trisotech-packages.yml
- group: agent
  href: https://artifacts.apis.io/trisotech/mcp/trisotech-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trisotech-mcp.yml
- group: design
  href: https://artifacts.apis.io/trisotech/asyncapi/trisotech-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/trisotech-events.yml
- group: design
  href: https://artifacts.apis.io/trisotech/components/trisotech-components.yml
  title: ''
  type: Components
  url: components/trisotech-components.yml
- group: design
  href: https://artifacts.apis.io/trisotech/data-model/trisotech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trisotech-data-model.yml
- group: agent
  href: https://artifacts.apis.io/trisotech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/trisotech/llms/trisotech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trisotech-llms.txt
- group: commercial
  href: https://artifacts.apis.io/trisotech/terms/trisotech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trisotech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trisotech/privacy/trisotech-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trisotech-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trisotech/compliance/trisotech-compliance.yml
  title: ''
  type: Attestations
  url: compliance/trisotech-compliance.yml
- group: other
  href: https://artifacts.apis.io/trisotech/eligibility/trisotech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trisotech-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trisotech/ai-preferences/trisotech-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trisotech-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trisotech/data-license/trisotech-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trisotech-data-license.yml
created: '2026-09-02'
description: 'Trisotech is a Montreal, Canada software company, founded in 1996, that builds the Digital Enterprise Suite — a standards-anchored low-code platform for modelling and automating business processes, cases and decisions. Its modelers implement the OMG trio of BPMN 2.0, CMMN 1.1 and DMN with FEEL, and its Digital Automation Suite executes those same models as live services. Trisotech''s founder chairs OMG work on those standards, and the product line reflects it: services publish themselves as OpenAPI, as containers, as CDS Hooks discovery endpoints and SMART on FHIR applications for healthcare, and as Model Context Protocol servers for AI agents. The platform is sold into healthcare, finance and the public sector, and the machine-readable surface is a 129-operation OAuth 2 Public API for repository, deployment, identity and administration work, plus a per-service Automation API and a SPARQL endpoint over the Digital Enterprise Graph.'
finops:
- has_sources: true
  method: derived
  name: Trisotech Finops
  primary_unit: ''
  service_category: ''
  slug: trisotech-finops
  template: true
image: https://www.trisotech.com/wp-content/themes/trisotech/images/logo-trisotech-brand.png
layout: provider
mcp_servers:
- description: Trisotech ships a real, first-party MCP server, but it is generated per customer rather than published as one vendor endpoint. Every service in a customer's Service Library — each DMN decision service
  name: Trisotech Service Library MCP Server
  slug: trisotech-service-library-mcp-server
modified: '2026-09-02'
name: Trisotech
nav: Providers
network: true
overview: 'Trisotech is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business Process Management, Decision Management, Workflow Automation, Low-Code, and BPMN.


  The Trisotech catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Trisotech''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Trisotech Plans Pricing
  plan_count: 0
  slug: trisotech-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Trisotech Rate Limits
  slug: trisotech-rate-limits
scopes:
- name: Trisotech Scopes
  scope_count: 20
  slug: trisotech-scopes
  summary_line: 20 scopes · authorization_code/client_credentials
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.73
      facet: regulatory
      mean: 12.1
      score: 37.0
      weight: 0.15
    base: 53.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.99
  coverage:
    artifact_dirs: 34
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 64.5
    discoverability: 70.0
    operational_transparency: 50.0
  previous_composite: 57.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 37.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trisotech/trisotech-2026-10-11T131204.png
security:
- kind: authentication
  name: Trisotech Authentication
  slug: trisotech-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Trisotech Domain Security
  slug: trisotech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Trisotech Vulnerability Disclosure
  slug: trisotech-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Trisotech Trust Center
  slug: trisotech-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2013, SOC 3
skill_count: 4
skills:
- name: trisotech-deploy-a-service
  slug: trisotech-deploy-a-service
  url: https://artifacts.apis.io/trisotech/skills/trisotech-deploy-a-service.md
- name: trisotech-find-and-route-user-tasks
  slug: trisotech-find-and-route-user-tasks
  url: https://artifacts.apis.io/trisotech/skills/trisotech-find-and-route-user-tasks.md
- name: trisotech-promote-models-with-governance
  slug: trisotech-promote-models-with-governance
  url: https://artifacts.apis.io/trisotech/skills/trisotech-promote-models-with-governance.md
- name: trisotech-subscribe-to-events
  slug: trisotech-subscribe-to-events
  url: https://artifacts.apis.io/trisotech/skills/trisotech-subscribe-to-events.md
slug: trisotech
tags:
- Business Process Management
- Decision Management
- Workflow Automation
- Low-Code
- BPMN
- DMN
- CMMN
- Healthcare
- FHIR
- Clinical Decision Support
- Standards
- AI Agents
- MCP
- Enterprise Architecture
website: https://www.trisotech.com/
---
