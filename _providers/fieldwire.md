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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Fieldwire Agentic Access
  operation_count: 43
  slug: fieldwire-agentic-access
  summary_line: 43 operations · 19 acting
api_count: 6
apis:
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Actual cost entries logged against budget lines.
  name: Fieldwire Actual Costs API
  slug: fieldwire-actual-costs-api
- baseURL: https://client-api.super.fieldwire.com
  baseurl_source: spec
  description: Refresh-token / JWT exchange and session management.
  name: Fieldwire Authentication API
  slug: fieldwire-authentication-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Project budget line items tied to tier cost codes.
  name: Fieldwire Budget Line Items API
  slug: fieldwire-budget-line-items-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: BIM and BIM versions attached to a project.
  name: Fieldwire Building Information Models API
  slug: fieldwire-building-information-models-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Project change orders that adjust scope and budget.
  name: Fieldwire Change Orders API
  slug: fieldwire-change-orders-api
- baseURL: https://client-api.super.fieldwire.com
  baseurl_source: spec
  description: Account-level custom stamps used on markups across projects.
  name: Fieldwire Custom Stamps API
  slug: fieldwire-custom-stamps-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Inputs (text, number, photo, signature, choice, etc.) inside a section.
  name: Fieldwire Form Inputs API
  slug: fieldwire-form-inputs-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Captured form responses per project.
  name: Fieldwire Form Records API
  slug: fieldwire-form-records-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Section structure within a form template.
  name: Fieldwire Form Sections API
  slug: fieldwire-form-sections-api
- baseURL: https://client-api.super.fieldwire.com
  baseurl_source: spec
  description: Account-level form template lifecycle, duplication, and transfer.
  name: Fieldwire Form Templates API
  slug: fieldwire-form-templates-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Single and multi-hyperlink jumps between sheets.
  name: Fieldwire Hyperlinks API
  slug: fieldwire-hyperlinks-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Requests for Information lifecycle.
  name: Fieldwire RFIs API
  slug: fieldwire-rfis-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Sheet upload and version management.
  name: Fieldwire Sheets API
  slug: fieldwire-sheets-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Specification sections used to organise submittals.
  name: Fieldwire Spec Sections API
  slug: fieldwire-spec-sections-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Submittal lifecycle, approvals, and types.
  name: Fieldwire Submittals API
  slug: fieldwire-submittals-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Webhook subscription lifecycle.
  name: Fieldwire Subscriptions API
  slug: fieldwire-subscriptions-api
- baseURL: https://client-api.super.fieldwire.com
  baseurl_source: spec
  description: Account-level user, role, and permission management.
  name: Fieldwire Users API
  slug: fieldwire-users-api
- baseURL: https://client-api.us.fieldwire.com/api/v3
  baseurl_source: spec
  description: Floorplan lifecycle, hierarchy, and collections.
  name: Fieldwire Floor Plans API
  slug: fieldwire-floor-plans-api
artifact_total: 96
asyncapis:
- description: Outbound webhook events delivered by Fieldwire to subscriber `post_url` endpoints. Subscribers register through the Webhooks REST API; Fieldwire POSTs JSON payloads describing entity changes (created,
  name: Fieldwire Webhooks
  slug: fieldwire-webhooks-asyncapi
collections:
- collection_type: postman
  name: Fieldwire Account Actual Costs API
  slug: postman-fieldwire-actual-costs-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Attachments API
  slug: postman-fieldwire-attachments-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Authentication API
  slug: postman-fieldwire-authentication-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Bubbles API
  slug: postman-fieldwire-bubbles-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Budget Line Items API
  slug: postman-fieldwire-budget-line-items-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Building Information Models API
  slug: postman-fieldwire-building-information-models-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Change Orders API
  slug: postman-fieldwire-change-orders-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Custom Stamps API
  slug: postman-fieldwire-custom-stamps-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Floorplans API
  slug: postman-fieldwire-floorplans-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Inputs API
  slug: postman-fieldwire-form-inputs-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Records API
  slug: postman-fieldwire-form-records-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Sections API
  slug: postman-fieldwire-form-sections-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Form Templates API
  slug: postman-fieldwire-form-templates-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Hyperlinks API
  slug: postman-fieldwire-hyperlinks-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Markups API
  slug: postman-fieldwire-markups-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Project Stats API
  slug: postman-fieldwire-project-stats-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Project Teams API
  slug: postman-fieldwire-project-teams-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Project Users API
  slug: postman-fieldwire-project-users-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Projects API
  slug: postman-fieldwire-projects-api
- collection_type: postman
  name: Fieldwire Account Actual Costs RFIs API
  slug: postman-fieldwire-rfis-api
- collection_type: postman
  name: Fieldwire Account Actual Costs S3 Tokens API
  slug: postman-fieldwire-s3-tokens-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Sheets API
  slug: postman-fieldwire-sheets-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Spec Sections API
  slug: postman-fieldwire-spec-sections-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Submittals API
  slug: postman-fieldwire-submittals-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Subscriptions API
  slug: postman-fieldwire-subscriptions-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Task Check Items API
  slug: postman-fieldwire-task-check-items-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Task Relations API
  slug: postman-fieldwire-task-relations-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Tasks API
  slug: postman-fieldwire-tasks-api
- collection_type: postman
  name: Fieldwire Account Actual Costs Users API
  slug: postman-fieldwire-users-api
- collection_type: open
  name: Fieldwire Account API
  slug: open-fieldwire-account-api
- collection_type: open
  name: Fieldwire Account Actual Costs API
  slug: open-fieldwire-actual-costs-api
- collection_type: open
  name: Fieldwire Account Actual Costs Attachments API
  slug: open-fieldwire-attachments-api
- collection_type: open
  name: Fieldwire Account Actual Costs Authentication API
  slug: open-fieldwire-authentication-api
- collection_type: open
  name: Fieldwire Account Actual Costs Bubbles API
  slug: open-fieldwire-bubbles-api
- collection_type: open
  name: Fieldwire Account Actual Costs Budget Line Items API
  slug: open-fieldwire-budget-line-items-api
- collection_type: open
  name: Fieldwire Account Actual Costs Building Information Models API
  slug: open-fieldwire-building-information-models-api
- collection_type: open
  name: Fieldwire Account Actual Costs Change Orders API
  slug: open-fieldwire-change-orders-api
- collection_type: open
  name: Fieldwire Account Actual Costs Custom Stamps API
  slug: open-fieldwire-custom-stamps-api
- collection_type: open
  name: Fieldwire Project Financials API
  slug: open-fieldwire-financials-api
- collection_type: open
  name: Fieldwire Account Actual Costs Floorplans API
  slug: open-fieldwire-floorplans-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Inputs API
  slug: open-fieldwire-form-inputs-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Records API
  slug: open-fieldwire-form-records-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Sections API
  slug: open-fieldwire-form-sections-api
- collection_type: open
  name: Fieldwire Account Actual Costs Form Templates API
  slug: open-fieldwire-form-templates-api
- collection_type: open
  name: Fieldwire Forms API
  slug: open-fieldwire-forms-api
- collection_type: open
  name: Fieldwire Account Actual Costs Hyperlinks API
  slug: open-fieldwire-hyperlinks-api
- collection_type: open
  name: Fieldwire Account Actual Costs Markups API
  slug: open-fieldwire-markups-api
- collection_type: open
  name: Fieldwire Plans and Sheets API
  slug: open-fieldwire-plans-api
- collection_type: open
  name: Fieldwire Account Actual Costs Project Stats API
  slug: open-fieldwire-project-stats-api
- collection_type: open
  name: Fieldwire Account Actual Costs Project Teams API
  slug: open-fieldwire-project-teams-api
- collection_type: open
  name: Fieldwire Account Actual Costs Project Users API
  slug: open-fieldwire-project-users-api
- collection_type: open
  name: Fieldwire Account Actual Costs Projects API
  slug: open-fieldwire-projects-api
- collection_type: open
  name: Fieldwire Account Actual Costs RFIs API
  slug: open-fieldwire-rfis-api
- collection_type: open
  name: Fieldwire RFIs and Submittals API
  slug: open-fieldwire-rfis-submittals-api
- collection_type: open
  name: Fieldwire Account Actual Costs S3 Tokens API
  slug: open-fieldwire-s3-tokens-api
- collection_type: open
  name: Fieldwire Account Actual Costs Sheets API
  slug: open-fieldwire-sheets-api
- collection_type: open
  name: Fieldwire Account Actual Costs Spec Sections API
  slug: open-fieldwire-spec-sections-api
- collection_type: open
  name: Fieldwire Account Actual Costs Submittals API
  slug: open-fieldwire-submittals-api
- collection_type: open
  name: Fieldwire Account Actual Costs Subscriptions API
  slug: open-fieldwire-subscriptions-api
- collection_type: open
  name: Fieldwire Account Actual Costs Task Check Items API
  slug: open-fieldwire-task-check-items-api
- collection_type: open
  name: Fieldwire Account Actual Costs Task Relations API
  slug: open-fieldwire-task-relations-api
- collection_type: open
  name: Fieldwire Account Actual Costs Tasks API
  slug: open-fieldwire-tasks-api
- collection_type: open
  name: Fieldwire Account Actual Costs Users API
  slug: open-fieldwire-users-api
- collection_type: open
  name: Fieldwire Webhooks API
  slug: open-fieldwire-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/fieldwire/plans/fieldwire-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fieldwire-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/fieldwire/finops/fieldwire-finops.yml
  title: ''
  type: FinOps
  url: finops/fieldwire-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.fieldwire.com/
- group: other
  href: https://artifacts.apis.io/fieldwire/capabilities/fieldwire-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fieldwire-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fieldwire/overview
- group: agent
  href: https://artifacts.apis.io/fieldwire/agentic-access/fieldwire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fieldwire-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fieldwire/security/fieldwire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fieldwire-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fieldwire/authentication/fieldwire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fieldwire-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.fieldwire.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fieldwire.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.fieldwire.com/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developers.fieldwire.com/docs/authentication
- group: operate
  title: ''
  type: RateLimits
  url: https://developers.fieldwire.com/docs/rate-limiting
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fieldwire.com/docs/pagination
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fieldwire.com/docs/filtering
- group: design
  title: ''
  type: Versioning
  url: https://developers.fieldwire.com/docs/versioning
- group: operate
  title: ''
  type: FAQ
  url: https://developers.fieldwire.com/docs/frequently-asked-questions
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.fieldwire.com/changelog
- group: other
  title: ''
  type: RSS
  url: https://developers.fieldwire.com/changelog.rss
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.fieldwire.com/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fieldwire.com/
- group: operate
  title: ''
  type: Support
  url: https://help.fieldwire.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://help.fieldwire.com/hc/en-us/articles/205097173-Introduction-to-the-Fieldwire-API
- group: docs
  title: ''
  type: Documentation
  url: https://www.fieldwire.com/integrations/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fieldwire.com/integrations/fieldwire/api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fieldwire
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Fieldwire/fieldwire_ruby_sample
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Fieldwire/fieldwire_java_sample
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fieldwire.com/pricing/
- group: commercial
  title: ''
  type: Plans
  url: https://www.fieldwire.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fieldwire.com/about/
- group: auth
  title: ''
  type: Security
  url: https://www.fieldwire.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fieldwire.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fieldwire.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fieldwire
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Fieldwire
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@fieldwire
- group: docs
  title: ''
  type: Documentation
  url: https://www.hilti.com
created: '2026-05-25'
description: Fieldwire is a construction field-management platform. Its API covers plans and drawings, tasks and punch lists, forms, change orders, budget line items and actual costs, BIM models, and the people and companies attached to a project.
examples:
- key_count: 4
  name: Fieldwire Create Task Example
  slug: fieldwire-create-task-example
finops:
- has_sources: true
  method: derived
  name: Fieldwire Finops
  primary_unit: user / month billed annually
  service_category: ''
  slug: fieldwire-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fieldwire.png
json_schemas:
- name: Fieldwire Task
  property_count: 18
  slug: fieldwire-task
jsonld:
- class_count: 0
  name: Fieldwire Context
  property_count: 9
  slug: fieldwire-context
layout: provider
modified: '2026-09-15'
name: Fieldwire
nav: Providers
network: true
overview: 'Fieldwire publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Actual Costs API, Authentication API, Budget Line Items API, and 15 more. Tagged areas include Construction, Construction Technology, Field Management, Punch List, and Plans.


  The Fieldwire catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Fieldwire''s developer surface includes authentication, developer portal, documentation, getting-started guide, FAQ, changelog, support, and 31 more developer resources.'
plans:
- name: Fieldwire Plans Pricing
  plan_count: 5
  slug: fieldwire-plans-pricing
- name: Fieldwire Price Estimates
  plan_count: 0
  slug: fieldwire-price-estimates
random_paper: 19
rate_limits:
- limit_count: 1
  name: Fieldwire Rate Limits
  slug: fieldwire-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Fieldwire — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: fieldwire-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fieldwire — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fieldwire-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Fieldwire API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: fieldwire-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.5
    catalog_earned_first_party: 12.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 13.6
    contract_quality: 61.0
    developer_ergonomics: 56.0
    discoverability: 62.5
    operational_transparency: 47.6
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fieldwire/fieldwire-2026-06-20T181155.png
security:
- kind: authentication
  name: Fieldwire Authentication
  slug: fieldwire-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fieldwire Domain Security
  slug: fieldwire-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fieldwire
tags:
- Construction
- Construction Technology
- Field Management
- Punch List
- Plans
- Drawings
- BIM
- Forms
- Inspection
- Project Management
- Hilti
website: https://www.fieldwire.com/
---
