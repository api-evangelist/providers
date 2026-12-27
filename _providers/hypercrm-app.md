---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 148
  human_in_the_loop: 3
  name: HyperCRM Agentic Access
  operation_count: 238
  slug: hypercrm-app-agentic-access
  summary_line: 238 operations · 148 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The signed-in user and their context.
  name: HyperCRM Account API
  slug: hypercrm-app-account-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: 'The calendar: booking, rescheduling, and availability.'
  name: HyperCRM Appointments API
  slug: hypercrm-app-appointments-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Patient ledgers and invoices. Entries are voided, never deleted.
  name: HyperCRM Billing API
  slug: hypercrm-app-billing-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: 'The signed-in member''s own calendars: a private subscription link for calendar apps, and a connection that pushes their appointments into their Google calendar. Each member manages only their own; the'
  name: HyperCRM Calendar sync API
  slug: hypercrm-app-calendar-sync-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The chairs, rooms, or resources appointments are booked against.
  name: HyperCRM Chairs API
  slug: hypercrm-app-chairs-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The companies a practice issues receipts and invoices as at some of its locations, each with its own tax ID, tax settings and document series. A location names one with `companyId`.
  name: HyperCRM Companies API
  slug: hypercrm-app-companies-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The tooth chart (FDI numbering), the gum (periodontal) chart and the photo records, for dental practices only. Other practice types get `403 pack_feature_unavailable`.
  name: HyperCRM Dental chart API
  slug: hypercrm-app-dental-chart-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: 'The education programme''s coordinator area: an institution''s course coordinators run courses, and each student gets a practice of their own on a free trial for as long as the course lasts. Coordinator'
  name: HyperCRM Education API
  slug: hypercrm-app-education-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Patient file storage, via a three-step direct-to-blob upload.
  name: HyperCRM Files API
  slug: hypercrm-app-files-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Form definitions, patient links, and submissions.
  name: HyperCRM Forms API
  slug: hypercrm-app-forms-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The places a practice sees patients, for a practice with more than one. Each chair may stand in one. In effect only while the owner's `multiLocationEnabled` setting is on.
  name: HyperCRM Locations API
  slug: hypercrm-app-locations-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The API's own machine-readable description.
  name: HyperCRM Meta API
  slug: hypercrm-app-meta-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: In-app notifications, scoped to the calling user.
  name: HyperCRM Notifications API
  slug: hypercrm-app-notifications-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The OAuth 2.1 authorization server third-party clients use.
  name: HyperCRM OAuth API
  slug: hypercrm-app-oauth-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: 'Migrating a patient list in from another system: upload a CSV, check the dry run, then apply it in batches.'
  name: HyperCRM Patient import API
  slug: hypercrm-app-patient-import-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Patient records and their clinical notes.
  name: HyperCRM Patients API
  slug: hypercrm-app-patients-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Practice profile, staff, invitations, and the audit trail.
  name: HyperCRM Practice API
  slug: hypercrm-app-practice-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Unauthenticated, patient-facing endpoints.
  name: HyperCRM Public API
  slug: hypercrm-app-public-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: 'Who, other than a patient, sends patients to the practice: colleagues, friends and family, channels. A patient''s `referrerId` names one; a referring patient is `referredByPatientId` instead. Not the r'
  name: HyperCRM Referrers API
  slug: hypercrm-app-referrers-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Aggregates and dashboard figures.
  name: HyperCRM Reports API
  slug: hypercrm-app-reports-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Cross-resource lookup.
  name: HyperCRM Search API
  slug: hypercrm-app-search-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The billable treatments a practice offers.
  name: HyperCRM Services API
  slug: hypercrm-app-services-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: 'The practice''s own plan with HyperCRM: what it is on, what it costs, and the hosted Stripe surfaces for paying and managing it. Distinct from `Billing`, which is what a patient owes a practice.'
  name: HyperCRM Subscription API
  slug: hypercrm-app-subscription-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: Labels for segmenting patients.
  name: HyperCRM Tags API
  slug: hypercrm-app-tags-api
- baseURL: https://app.hypercrm.app
  baseurl_source: declared
  description: The practice's own lists of diagnosis and treatment types a treatment course is tagged from, seeded from its pack. Items are archived, never deleted.
  name: HyperCRM Treatment picklists API
  slug: hypercrm-app-treatment-picklists-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/hypercrm-app/agentic-access/hypercrm-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hypercrm-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hypercrm-app/plans/hypercrm-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypercrm-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hypercrm-app/rules/hypercrm-app-rules.yml
  title: ''
  type: Spectral
  url: rules/hypercrm-app-rules.yml
- group: design
  href: https://artifacts.apis.io/hypercrm-app/json-ld/hypercrm-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hypercrm-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/hypercrm-app/vocabulary/hypercrm-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hypercrm-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hypercrm-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hypercrm-app/data-model/hypercrm-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hypercrm-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hypercrm-app/changelog/hypercrm-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hypercrm-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hypercrm-app/authentication/hypercrm-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypercrm-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/hypercrm-app/errors/hypercrm-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hypercrm-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hypercrm-app/conformance/hypercrm-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypercrm-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hypercrm-app/llms/hypercrm-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypercrm-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/hypercrm-app/mcp/hypercrm-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hypercrm-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hypercrm-app/well-known/hypercrm-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypercrm-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypercrm-app/hosts/hypercrm-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypercrm-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypercrm-app/vendors/hypercrm-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypercrm-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypercrm.app/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hypercrm.app/
- group: auth
  title: ''
  type: Security
  url: https://hypercrm.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypercrm.app/privacy
- group: other
  title: ''
  type: Leadership
  url: https://hypercrm.app/features/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://hypercrm.app/changelog
- group: auth
  href: https://artifacts.apis.io/hypercrm-app/security/hypercrm-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypercrm-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hypercrm.app
- group: docs
  title: ''
  type: Documentation
  url: https://hypercrm.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://hypercrm.app/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://hypercrm.app/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://hypercrm.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://hypercrm.app/contact
- group: company
  title: ''
  type: Blog
  url: https://hypercrm.app/blog
created: '2026-12-09'
description: HyperCRM provides practice‑management software for dental, medical, surgical, physiotherapy and aesthetic clinics. The platform combines scheduling, patient records, billing, online booking and AI‑assisted documentation in a single cloud service. Clinics can run a 30‑day free trial, then choose Essential or Complete plans, with encrypted data storage and role‑based access. HyperCRM’s API enables integration of appointments, records and payments into external systems.
image: https://hypercrm.app/og/home
jsonld:
- class_count: 1
  name: Hypercrm App Context
  property_count: 1
  slug: hypercrm-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at hypercrm.app requiring OAuth.
  name: HyperCRM MCP Server
  slug: hypercrm-app-mcp-yml
modified: '2026-12-09'
name: HyperCRM
nav: Providers
network: true
overview: 'HyperCRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Account API, Appointments API, Billing API, and 22 more. Tagged areas include Company, Practice Management, Healthcare, and Software-as-a-Service.


  The HyperCRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HyperCRM''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 23 more developer resources.'
plans:
- name: HyperCRM Plans Pricing
  plan_count: 2
  slug: hypercrm-app-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: HyperCRM API Rules
  rule_count: 66
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 10
  slug: hypercrm-app-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 48.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.7
  coverage:
    artifact_dirs: 23
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 61.6
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: HyperCRM Authentication
  slug: hypercrm-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: HyperCRM Domain Security
  slug: hypercrm-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: hypercrm-app-cancel-subscription
  slug: hypercrm-app-cancel-subscription
  url: https://artifacts.apis.io/hypercrm-app/skills/hypercrm-app-cancel-subscription.md
- name: hypercrm-app-companies-manage
  slug: hypercrm-app-companies-manage
  url: https://artifacts.apis.io/hypercrm-app/skills/hypercrm-app-companies-manage.md
- name: hypercrm-app-create-and-email-invoice
  slug: hypercrm-app-create-and-email-invoice
  url: https://artifacts.apis.io/hypercrm-app/skills/hypercrm-app-create-and-email-invoice.md
- name: hypercrm-app-mark-notifications-read
  slug: hypercrm-app-mark-notifications-read
  url: https://artifacts.apis.io/hypercrm-app/skills/hypercrm-app-mark-notifications-read.md
slug: hypercrm-app
tags:
- Company
- Practice Management
- Healthcare
- Software-as-a-Service
website: https://hypercrm.app
---
