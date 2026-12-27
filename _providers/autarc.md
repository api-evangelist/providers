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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: autarc Agentic Access
  operation_count: 69
  slug: autarc-agentic-access
  summary_line: 69 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Account API from autarc, for account.
  name: autarc Account API
  slug: autarc-account-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Customer Portal API from autarc, for customer portal.
  name: autarc Customer Portal API
  slug: autarc-customer-portal-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Customers API from autarc, for customers.
  name: autarc Customers API
  slug: autarc-customers-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Enquiries API from autarc, for enquiries.
  name: autarc Enquiries API
  slug: autarc-enquiries-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Files API from autarc, for files.
  name: autarc Files API
  slug: autarc-files-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Jobs API from autarc, for jobs.
  name: autarc Jobs API
  slug: autarc-jobs-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Offer API from autarc, for offer.
  name: autarc Offer API
  slug: autarc-offer-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Products API from autarc, for products.
  name: autarc Products API
  slug: autarc-products-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Project Stages API from autarc, for project stages.
  name: autarc Project Stages API
  slug: autarc-project-stages-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Projects API from autarc, for projects.
  name: autarc Projects API
  slug: autarc-projects-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The PV plannings API from autarc, for pv plannings.
  name: autarc PV plannings API
  slug: autarc-pv-plannings-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Radiators API from autarc, for radiators.
  name: autarc Radiators API
  slug: autarc-radiators-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Rooms API from autarc, for rooms.
  name: autarc Rooms API
  slug: autarc-rooms-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Subsidy Applications API from autarc, for subsidy applications.
  name: autarc Subsidy Applications API
  slug: autarc-subsidy-applications-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Tasks API from autarc, for tasks.
  name: autarc Tasks API
  slug: autarc-tasks-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Team Members API from autarc, for team members.
  name: autarc Team Members API
  slug: autarc-team-members-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Teams API from autarc, for teams.
  name: autarc Teams API
  slug: autarc-teams-api
- baseURL: https://api3.autarc.energy/v1
  baseurl_source: declared
  description: The Time entries API from autarc, for time entries.
  name: autarc Time entries API
  slug: autarc-time-entries-api
artifact_total: 36
asyncapis:
- description: ''
  name: Autarc Webhooks
  slug: autarc-webhooks
common:
- group: other
  href: https://artifacts.apis.io/autarc/capabilities/autarc-capability-edges.yml
  title: autarc Business Capability Map
  type: CapabilityMap
  url: capabilities/autarc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/autarc/agentic-access/autarc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autarc-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/autarc/rate-limits/autarc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autarc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autarc/plans/autarc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autarc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autarc/rules/autarc-rules.yml
  title: ''
  type: Spectral
  url: rules/autarc-rules.yml
- group: design
  href: https://artifacts.apis.io/autarc/json-ld/autarc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autarc-context.jsonld
- group: design
  href: https://artifacts.apis.io/autarc/vocabulary/autarc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autarc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autarc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autarc/asyncapi/autarc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autarc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autarc/data-model/autarc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autarc-data-model.yml
- group: operate
  href: https://artifacts.apis.io/autarc/changelog/autarc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autarc-changelog.yml
- group: design
  href: https://artifacts.apis.io/autarc/conventions/autarc-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autarc-conventions.yml
- group: design
  href: https://artifacts.apis.io/autarc/conventions/autarc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autarc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autarc/scopes/autarc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autarc-scopes.yml
- group: design
  href: https://artifacts.apis.io/autarc/lifecycle/autarc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autarc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autarc/errors/autarc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autarc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autarc/conformance/autarc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autarc-conformance.yml
- group: auth
  href: https://artifacts.apis.io/autarc/well-known/autarc-hilfe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autarc-hilfe-security.txt
- group: agent
  href: https://artifacts.apis.io/autarc/well-known/autarc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autarc-well-known.yml
- group: other
  href: https://artifacts.apis.io/autarc/hosts/autarc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autarc-hosts.yml
- group: build
  href: https://artifacts.apis.io/autarc/integrations/autarc-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/autarc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autarc/vendors/autarc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autarc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autarc/authentication/autarc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autarc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autarc/security/autarc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autarc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autarc.energy/global
- group: docs
  title: ''
  type: Documentation
  url: https://docs.autarc.energy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.autarc.energy/
- group: company
  title: ''
  type: Blog
  url: https://www.autarc.energy/global/company/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.autarc.energy/global/products/changelog
- group: start
  title: ''
  type: Login
  url: https://app.autarc.energy/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.autarc.energy/global/company/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.autarc.energy/global/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autarc.energy/global/data-privacy
- group: operate
  title: ''
  type: Support
  url: https://hilfe.autarc.energy/de/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autarc.energy/global/gtc
- group: build
  title: ''
  type: Integrations
  url: https://www.autarc.energy/global/products/interfaces
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/autarc-energy/
created: '2026-12-09'
description: autarc (autarc GmbH) builds an all-in-one, AI-driven operating system for energy installers -- companies that design and install heat pumps and solar panels -- combining office (CRM, quotes, invoices, customer portal), planning (room-by-room heat load with LiDAR scan, hydraulic balancing, PV planning, shading analysis) and construction-site field work in one platform. Its autarc 2.0 REST API exposes projects, customers, offers, files, jobs, rooms, PV plannings, subsidy applications and team data with API-key auth and signed webhooks.
image: https://cdn.prod.website-files.com/682978d18146f4911e1eb622/6867f3e98e40b444d141a45c_autarc-og.png
json_schemas:
- name: CreateEnquiryRequest
  property_count: 28
  slug: autarc-create-enquiry-request
- name: CreateJobRequest
  property_count: 12
  slug: autarc-create-job-request
- name: CreateOfferRequest
  property_count: 2
  slug: autarc-create-offer-request
- name: PatchOfferRequest
  property_count: 41
  slug: autarc-patch-offer-request
- name: PatchSubsidyApplicationRequest
  property_count: 46
  slug: autarc-patch-subsidy-application-request
- name: TechnicalFeasibility
  property_count: 81
  slug: autarc-technical-feasibility
jsonld:
- class_count: 86
  name: Autarc Context
  property_count: 507
  slug: autarc-context
layout: provider
modified: '2026-12-09'
name: autarc
nav: Providers
network: true
overview: 'autarc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Customer Portal API, Customers API, and 15 more. Tagged areas include Company, Energy, Heat Pumps, Solar, and Construction.


  The autarc catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  autarc''s developer surface includes changelog, authentication, documentation, API reference, engineering blog, pricing, support, and 30 more developer resources.'
plans:
- name: autarc Plans Pricing
  plan_count: 6
  slug: autarc-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: autarc Rate Limits
  slug: autarc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: autarc API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 11
  slug: autarc-rules
scopes:
- name: autarc Scopes
  scope_count: 2
  slug: autarc-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.27
      facet: regulatory
      mean: 13.2
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.92
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 50.0
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: autarc Authentication
  slug: autarc-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: autarc Domain Security
  slug: autarc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: autarc-import-offer
  slug: autarc-import-offer
  url: https://artifacts.apis.io/autarc/skills/autarc-import-offer.md
- name: autarc-onboard-customer-project
  slug: autarc-onboard-customer-project
  url: https://artifacts.apis.io/autarc/skills/autarc-onboard-customer-project.md
- name: autarc-sync-projects
  slug: autarc-sync-projects
  url: https://artifacts.apis.io/autarc/skills/autarc-sync-projects.md
slug: autarc
tags:
- Company
- Energy
- Heat Pumps
- Solar
- Construction
- CRM
- Field Service Management
- Webhook
website: https://www.autarc.energy/global
---
