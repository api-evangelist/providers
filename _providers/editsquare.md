---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for creating video renders, managing projects, templates, and teams.
  name: Edit Square API
  slug: edit-square-api
- baseURL: https://api.editsquare.com
  baseurl_source: declared
  description: A project is what someone builds in the editor and what renders are made from. Projects are read-only through the API.
  name: Edit Square Projects API
  phrasing_intents:
  - id: listProjects
    intent: List a team's projects
    question: Which projects does my team have?
  - id: getProject
    intent: Get a project
    question: How do I look up one project?
  phrasing_ops: 2
  slug: editsquare-projects-api
- baseURL: https://api.editsquare.com
  baseurl_source: declared
  description: A render turns a project into a video file. Create one, then poll it or wait for the webhook.
  name: Edit Square Renders API
  phrasing_intents:
  - id: listRenders
    intent: List renders of a project
    question: Which renders have been queued or completed for a project?
  - id: createRender
    intent: Render a project
    question: How do I generate a video from a project template?
  - id: getRender
    intent: Get a render's status and output
    question: Has my queued render finished, and where are the output videos?
  phrasing_ops: 3
  slug: editsquare-renders-api
- baseURL: https://api.editsquare.com
  baseurl_source: declared
  description: A team owns projects and is what renders are billed to. An API key reaches the teams its owner belongs to, plus every team under an account they administer.
  name: Edit Square Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams can my API key access?
  - id: getTeam
    intent: Get a team
    question: How do I look up one team by its ID?
  phrasing_ops: 2
  slug: editsquare-teams-api
- baseURL: https://api.editsquare.com
  baseurl_source: declared
  description: A template is the set of fields a project exposes for filling in when creating a render.
  name: Edit Square Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List a project's templates
    question: Which templates does my project expose?
  - id: getTemplate
    intent: Get a template's fields
    question: What values can I set on a template?
  phrasing_ops: 2
  slug: editsquare-templates-api
- baseURL: https://api.editsquare.com
  baseurl_source: declared
  description: The people on a team. `GET /v1/me` resolves the user an API key acts as - the quickest way to see what a key can reach.
  name: Edit Square Users API
  phrasing_intents:
  - id: getMe
    intent: Get the user behind my API key
    question: Which Edit Square user does my current API key belong to?
  - id: listUsers
    intent: List the members of a team
    question: Who are the members of my team?
  - id: getUser
    intent: Get a team member I share a team with
    question: How do I look up a team member's details?
  phrasing_ops: 3
  slug: editsquare-users-api
artifact_total: 22
asyncapis:
- description: ''
  name: Editsquare Webhooks
  slug: editsquare-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/editsquare/plans/editsquare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/editsquare-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/editsquare/rules/editsquare-rules.yml
  title: ''
  type: Spectral
  url: rules/editsquare-rules.yml
- group: design
  href: https://artifacts.apis.io/editsquare/json-ld/editsquare-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/editsquare-context.jsonld
- group: design
  href: https://artifacts.apis.io/editsquare/vocabulary/editsquare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/editsquare-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/editsquare/asyncapi/editsquare-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/editsquare-webhooks.yml
- group: design
  href: https://artifacts.apis.io/editsquare/data-model/editsquare-data-model.yml
  title: ''
  type: DataModel
  url: data-model/editsquare-data-model.yml
- group: design
  href: https://artifacts.apis.io/editsquare/conventions/editsquare-conventions.yml
  title: ''
  type: Conventions
  url: conventions/editsquare-conventions.yml
- group: auth
  href: https://artifacts.apis.io/editsquare/authentication/editsquare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/editsquare-authentication.yml
- group: design
  href: https://artifacts.apis.io/editsquare/errors/editsquare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/editsquare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/editsquare/conformance/editsquare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/editsquare-conformance.yml
- group: other
  href: https://artifacts.apis.io/editsquare/overlays/editsquare-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/editsquare-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/editsquare/llms/editsquare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/editsquare-llms.txt
- group: other
  href: https://artifacts.apis.io/editsquare/hosts/editsquare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/editsquare-hosts.yml
- group: other
  href: https://artifacts.apis.io/editsquare/vendors/editsquare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/editsquare-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://editsquare.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://editsquare.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://editsquare.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.editsquare.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.editsquare.com/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/editsquare/security/editsquare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/editsquare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://editsquare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.editsquare.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.editsquare.com/
- group: operate
  title: ''
  type: Support
  url: https://dashboard.editsquare.com/login
- group: commercial
  href: https://artifacts.apis.io/editsquare/terms/editsquare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/editsquare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/editsquare/privacy/editsquare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/editsquare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/editsquare/eligibility/editsquare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/editsquare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/editsquare/ai-preferences/editsquare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/editsquare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/editsquare/data-license/editsquare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/editsquare-data-license.yml
created: '2026-10-02'
description: Edit Square provides a browser‑based motion graphics editor that lets users create, template, and automate animated video at scale. Through a simple API, developers can generate renders by sending data to templates, retrieve finished videos, and integrate video creation into their applications. The platform offers a free tier for basic editing and paid plans with higher resolution, watermark‑free exports, cloud rendering, and team collaboration features. Edit Square aims to democratize video production for marketers, developers, and creators without requiring design expertise.
finops:
- has_sources: true
  method: derived
  name: Edit Square Finops
  primary_unit: subscription
  service_category: ''
  slug: editsquare-finops
  template: false
json_schemas:
- name: ProjectList
  property_count: 3
  slug: editsquare-project-list
- name: Project
  property_count: 7
  slug: editsquare-project
- name: RenderList
  property_count: 3
  slug: editsquare-render-list
- name: Render
  property_count: 9
  slug: editsquare-render
- name: Team
  property_count: 5
  slug: editsquare-team
- name: TemplateList
  property_count: 1
  slug: editsquare-template-list
- name: Template
  property_count: 7
  slug: editsquare-template
- name: User
  property_count: 3
  slug: editsquare-user
jsonld:
- class_count: 12
  name: Editsquare Context
  property_count: 27
  slug: editsquare-context
layout: provider
modified: '2026-10-02'
name: Edit Square
nav: Providers
network: true
overview: 'Edit Square publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Projects API, Renders API, Teams API, and 3 more. Tagged areas include Motion Graphics, Video Editing, and Cloud Rendering.


  The Edit Square catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Edit Square''s developer surface includes authentication, pricing, engineering blog, API reference, documentation, support, and 23 more developer resources.'
plans:
- name: Edit Square Plans Pricing
  plan_count: 4
  slug: editsquare-plans-pricing
- name: Edit Square Price Estimates
  plan_count: 0
  slug: editsquare-price-estimates
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Edit Square API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: editsquare-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.42
  coverage:
    artifact_dirs: 34
    catalog_earned: 70.8
    catalog_earned_first_party: 12.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 27.9
    discoverability: 60.7
    operational_transparency: 7.1
  previous_composite: 49.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/editsquare/editsquare-2026-10-11T104032.png
security:
- kind: authentication
  name: Edit Square Authentication
  slug: editsquare-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Edit Square Domain Security
  slug: editsquare-domain-security
  summary_line: TLSv1.3
slug: editsquare
tags:
- Motion Graphics
- Video Editing
- Cloud Rendering
website: https://editsquare.com/
---
