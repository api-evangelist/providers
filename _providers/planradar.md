---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create and manage approval requests for documents, plans, and tickets
  name: PlanRadar Approval Requests V2 API
  slug: planradar-approval-requests-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create and manage reusable approval workflow templates
  name: PlanRadar Approval Workflows V2 API
  slug: planradar-approval-workflows-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create PlanRadar Components/Plans
  name: PlanRadar Components-Plans API
  slug: planradar-components-plans-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Create PlanRadar Components/Plans
  name: PlanRadar Components V2 API
  slug: planradar-components-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: 'Document Management System: browse, manage and copy DMS nodes, ticket attachments and form-field attachments'
  name: PlanRadar DMS API
  slug: planradar-dms-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage your documents in PlanRadar, adding documents to a ticket is covered in the 'Tickets' section
  name: PlanRadar Documents API
  slug: planradar-documents-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Export tickets as Excel or PDF files
  name: PlanRadar Export API
  slug: planradar-export-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Read and manage ticket filters
  name: PlanRadar Filters V2 API
  slug: planradar-filters-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get your PlanRadar forms
  name: PlanRadar Forms API
  slug: planradar-forms-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage forms assigned to projects
  name: PlanRadar Forms / Project API
  slug: planradar-forms-project-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get your PlanRadar forms
  name: PlanRadar Forms V2 API
  slug: planradar-forms-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Gantt V2 API from PlanRadar — 7 operation(s) for gantt v2.
  name: PlanRadar Gantt V2 API
  slug: planradar-gantt-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Groups V2 API from PlanRadar — 2 operation(s) for groups v2.
  name: PlanRadar Groups V2 API
  slug: planradar-groups-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Attach images to tickets
  name: PlanRadar Images API
  slug: planradar-images-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Invitation V1 API from PlanRadar — 2 operation(s) for invitation v1.
  name: PlanRadar Invitation V1 API
  slug: planradar-invitation-v1-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Invitations API from PlanRadar — 6 operation(s) for invitations.
  name: PlanRadar Invitations API
  slug: planradar-invitations-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get the lists that you defined in your account
  name: PlanRadar List API
  slug: planradar-list-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get the lists that you defined in your account
  name: PlanRadar List V2 API
  slug: planradar-list-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Login API from PlanRadar — 1 operation(s) for login.
  name: PlanRadar Login API
  slug: planradar-login-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage all your account related notifications
  name: PlanRadar Notifications API
  slug: planradar-notifications-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Load/Manage plans
  name: PlanRadar Plans V2 API
  slug: planradar-plans-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage project reports in your account
  name: PlanRadar Project Reports API
  slug: planradar-project-reports-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage project report templates
  name: PlanRadar Project Reports Templates API
  slug: planradar-project-reports-templates-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Read your projects, add or remove members to the project
  name: PlanRadar Projects API
  slug: planradar-projects-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Read your projects
  name: PlanRadar Projects V2 API
  slug: planradar-projects-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get all the report templates of your account in order to be able to export tickets with them
  name: PlanRadar Report Templates V2 API
  slug: planradar-report-templates-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Get the roles that you have defined in your account
  name: PlanRadar Roles API
  slug: planradar-roles-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage roles defined in your account
  name: PlanRadar Roles V2 API
  slug: planradar-roles-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage site view runs, points, and attachments
  name: PlanRadar Site View API
  slug: planradar-site-view-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Steps V2 API from PlanRadar — 2 operation(s) for steps v2.
  name: PlanRadar Steps V2 API
  slug: planradar-steps-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: New APIs to manage all ticket related attachments (Audio, Video, Images, Documents)
  name: PlanRadar Ticket Attachments API
  slug: planradar-ticket-attachments-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The Ticket Imports API from PlanRadar — 1 operation(s) for ticket imports.
  name: PlanRadar Ticket Imports API
  slug: planradar-ticket-imports-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: All operations on PlanRadar tickets
  name: PlanRadar Tickets API
  slug: planradar-tickets-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: All operations on PlanRadar tickets
  name: PlanRadar Tickets V2 API
  slug: planradar-tickets-v2-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: Manage all users in your account
  name: PlanRadar Users V1 API
  slug: planradar-users-v1-api
- baseURL: https://www.planradar.com/api/v1
  baseurl_source: declared
  description: The videos API from PlanRadar — 3 operation(s) for videos.
  name: PlanRadar Videos API
  slug: planradar-videos-api
artifact_total: 83
asyncapis:
- description: ''
  name: Planradar Webhooks
  slug: planradar-webhooks
collections:
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 API
  slug: open-planradar-approval-requests-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Approval Workflows V2 API
  slug: open-planradar-approval-workflows-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Components-Plans API
  slug: open-planradar-components-plans-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Components V2 API
  slug: open-planradar-components-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 DMS API
  slug: open-planradar-dms-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Documents API
  slug: open-planradar-documents-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Export API
  slug: open-planradar-export-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Filters V2 API
  slug: open-planradar-filters-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Forms API
  slug: open-planradar-forms-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Forms / Project API
  slug: open-planradar-forms-project-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Forms V2 API
  slug: open-planradar-forms-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Gantt V2 API
  slug: open-planradar-gantt-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Groups V2 API
  slug: open-planradar-groups-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Images API
  slug: open-planradar-images-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Invitation V1 API
  slug: open-planradar-invitation-v1-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Invitations API
  slug: open-planradar-invitations-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 List API
  slug: open-planradar-list-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 List V2 API
  slug: open-planradar-list-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Login API
  slug: open-planradar-login-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Notifications API
  slug: open-planradar-notifications-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Plans V2 API
  slug: open-planradar-plans-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Project Reports API
  slug: open-planradar-project-reports-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Project Reports Templates API
  slug: open-planradar-project-reports-templates-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Projects API
  slug: open-planradar-projects-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Projects V2 API
  slug: open-planradar-projects-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Report Templates V2 API
  slug: open-planradar-report-templates-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Roles API
  slug: open-planradar-roles-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Roles V2 API
  slug: open-planradar-roles-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Site View API
  slug: open-planradar-site-view-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Steps V2 API
  slug: open-planradar-steps-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Ticket Attachments API
  slug: open-planradar-ticket-attachments-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Ticket Imports API
  slug: open-planradar-ticket-imports-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Tickets API
  slug: open-planradar-tickets-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Tickets V2 API
  slug: open-planradar-tickets-v2-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 Users V1 API
  slug: open-planradar-users-v1-api
- collection_type: open
  name: PlanRadar's API Documentation Approval Requests V2 videos API
  slug: open-planradar-videos-api
common:
- group: commercial
  href: https://artifacts.apis.io/planradar/plans/planradar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planradar-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/planradar/capabilities/planradar-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/planradar-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/planradar/security/planradar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planradar-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/planradar/authentication/planradar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planradar-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.planradar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.planradar.com/hc/en-gb/categories/15480406372381
- group: docs
  title: ''
  type: Documentation
  url: https://help.planradar.com/hc/en-gb/articles/15480453097373-Open-API-Overview
- group: docs
  title: ''
  type: APIReference
  url: https://www.planradar.com/api-docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.planradar.com/quick-start-guides/welcome/
- group: operate
  title: ''
  type: Support
  url: https://help.planradar.com/hc
- group: company
  title: ''
  type: Blog
  url: https://www.planradar.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.planradar.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.planradar.com/registration/
- group: start
  title: ''
  type: Login
  url: https://planradar.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planradar.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planradar.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.planradar.com/hc/en-gb/articles/28730384282653
- group: design
  href: https://artifacts.apis.io/planradar/errors/planradar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planradar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planradar/conventions/planradar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planradar-conventions.yml
- group: design
  href: https://artifacts.apis.io/planradar/data-model/planradar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planradar-data-model.yml
- group: agent
  href: https://artifacts.apis.io/planradar/mcp/planradar-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/planradar-mcp.yml
- group: design
  href: https://artifacts.apis.io/planradar/conformance/planradar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planradar-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.planradar.com/data-security-and-privacy-at-planradar/
- group: auth
  href: https://artifacts.apis.io/planradar/security/planradar-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/planradar-trust-center.yml
- group: design
  href: https://artifacts.apis.io/planradar/lifecycle/planradar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planradar-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planradar/asyncapi/planradar-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/planradar-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/planradar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/planradar/llms/planradar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planradar-llms.txt
- group: other
  href: https://artifacts.apis.io/planradar/overlays/planradar-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/planradar-openapi-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/planradar/changelog/planradar-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/planradar-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/planradar/terms/planradar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planradar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planradar/eligibility/planradar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planradar-eligibility.yml
- group: other
  href: https://artifacts.apis.io/planradar/privacy/planradar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planradar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planradar/compliance/planradar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/planradar-compliance.yml
created: '2026-07-17'
description: PlanRadar is a SaaS platform for construction and real estate documentation, defect and task management, and site inspections, used by builders, owners, facility managers, architects and engineers in more than 75 countries. Its secure REST Open API (v1 and v2) lets Pro and Enterprise customers read and manage projects, tickets, documents, DMS nodes, forms, plans, roles, approval requests and workflows, and Site View captures, generate asynchronous Excel and PDF exports, and subscribe to event webhooks. PlanRadar Connect, built on Workato, layers 200+ no-code integrations on top of the API for tools such as SharePoint, Power BI, Salesforce, Procore, SAP, Jira and Slack.
finops:
- has_sources: true
  method: derived
  name: PlanRadar Finops
  primary_unit: user
  service_category: ''
  slug: planradar-finops
  template: false
image: https://www.planradar.com/wp-content/themes/planradar/images/favicon_192.png
layout: provider
modified: '2026-07-20'
name: PlanRadar
nav: Providers
network: true
overview: 'PlanRadar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Approval Requests V2 API, Approval Workflows V2 API, Components-Plans API, and 33 more. Tagged areas include Company, Construction, Real Estate, Project Management, and Documentation.


  The PlanRadar catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PlanRadar''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: PlanRadar Plans Pricing
  plan_count: 4
  slug: planradar-plans-pricing
- name: PlanRadar Price Estimates
  plan_count: 0
  slug: planradar-price-estimates
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: PlanRadar API Rules
  rule_count: 50
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 13
  slug: planradar-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.34
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 45.9
    developer_ergonomics: 49.4
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 53.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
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
    score: 23.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/planradar/planradar-2026-08-17T081300.png
security:
- kind: authentication
  name: PlanRadar Authentication
  slug: planradar-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PlanRadar Domain Security
  slug: planradar-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: PlanRadar Trust Center
  slug: planradar-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 3
skills:
- name: Raise a PlanRadar document approval request
  slug: planradar-approval-request
- name: Create a PlanRadar ticket with a document
  slug: planradar-create-ticket
- name: Export PlanRadar project tickets to Excel or PDF
  slug: planradar-export-tickets
slug: planradar
tags:
- Company
- Construction
- Real Estate
- Project Management
- Documentation
- Defect Management
- Field Service Management
- Facility Management
- BIM
- Software-as-a-Service
website: https://www.planradar.com/
---
