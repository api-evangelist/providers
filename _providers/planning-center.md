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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Planning Center Agentic Access
  operation_count: 61
  slug: planning-center-agentic-access
  summary_line: 61 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Church calendaring, events, and facility resources.
  name: Planning Center Calendar API
  slug: planning-center-calendar-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Attendance, events, locations, and stations.
  name: Planning Center Check-Ins API
  slug: planning-center-check-ins-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Donations, funds, batches, payment sources, and pledges.
  name: Planning Center Giving API
  slug: planning-center-giving-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Small groups, memberships, and group events.
  name: Planning Center Groups API
  slug: planning-center-groups-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: People, households, contact info, lists, forms, and workflows.
  name: Planning Center People API
  slug: planning-center-people-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Sermon channels, series, episodes, and speakers (read-only).
  name: Planning Center Publishing API
  slug: planning-center-publishing-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Event signups, attendees, categories, and campuses.
  name: Planning Center Registrations API
  slug: planning-center-registrations-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Service planning - service types, plans, songs, teams.
  name: Planning Center Services API
  slug: planning-center-services-api
- baseURL: https://api.planningcenteronline.com/people/v2
  baseurl_source: declared
  description: Cross-product event subscriptions and deliveries.
  name: Planning Center Webhooks API
  slug: planning-center-webhooks-api
artifact_total: 34
collections:
- collection_type: open
  name: Planning Center Calendar API
  slug: open-planning-center-calendar-api
- collection_type: open
  name: Planning Center Calendar Check-Ins API
  slug: open-planning-center-check-ins-api
- collection_type: open
  name: Planning Center Calendar Giving API
  slug: open-planning-center-giving-api
- collection_type: open
  name: Planning Center Calendar Groups API
  slug: open-planning-center-groups-api
- collection_type: open
  name: Planning Center Calendar People API
  slug: open-planning-center-people-api
- collection_type: open
  name: Planning Center Calendar Publishing API
  slug: open-planning-center-publishing-api
- collection_type: open
  name: Planning Center Calendar Registrations API
  slug: open-planning-center-registrations-api
- collection_type: open
  name: Planning Center Calendar Services API
  slug: open-planning-center-services-api
- collection_type: open
  name: Planning Center Calendar Webhooks API
  slug: open-planning-center-webhooks-api
- collection_type: open
  name: Planning Center API
  slug: open-planning-center
common:
- group: agent
  href: https://artifacts.apis.io/planning-center/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/planning-center/lifecycle/planning-center-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planning-center-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/planning-center/rules/planning-center-rules.yml
  title: ''
  type: Spectral
  url: rules/planning-center-rules.yml
- group: design
  href: https://artifacts.apis.io/planning-center/json-ld/planning-center-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/planning-center-context.jsonld
- group: design
  href: https://artifacts.apis.io/planning-center/vocabulary/planning-center-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/planning-center-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/planning-center/data-model/planning-center-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planning-center-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.planningcenter.com/security
- group: design
  href: https://artifacts.apis.io/planning-center/errors/planning-center-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planning-center-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planning-center/conformance/planning-center-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planning-center-conformance.yml
- group: agent
  href: https://artifacts.apis.io/planning-center/well-known/planning-center-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planning-center-well-known.yml
- group: other
  href: https://artifacts.apis.io/planning-center/hosts/planning-center-hosts.yml
  title: ''
  type: Hosts
  url: hosts/planning-center-hosts.yml
- group: build
  href: https://artifacts.apis.io/planning-center/integrations/planning-center-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/planning-center-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/planning-center/vendors/planning-center-vendors.yml
  title: ''
  type: Vendors
  url: vendors/planning-center-vendors.yml
- group: build
  href: https://artifacts.apis.io/planning-center/packages/planning-center-packages.yml
  title: ''
  type: SDKs
  url: packages/planning-center-packages.yml
- group: build
  href: https://artifacts.apis.io/planning-center/packages/planning-center-packages.yml
  title: ''
  type: Packages
  url: packages/planning-center-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planningcenter.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.planningcenter.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.planningcenter.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.planningcenter.com/blog/2012/10/signup-sheets
- group: auth
  title: ''
  type: Security
  url: https://www.planningcenter.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planningcenter.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.planningcenter.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.planningcenter.com/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.planningcenter.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.planningcenteronline.com/docs
- group: other
  href: https://artifacts.apis.io/planning-center/capabilities/planning-center-capability-edges.yml
  title: Planning Center Business Capability Map
  type: CapabilityMap
  url: capabilities/planning-center-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/planning-center/agentic-access/planning-center-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/planning-center-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/planning-center/security/planning-center-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/planning-center-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/planning-center/security/planning-center-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/planning-center-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/planning-center/security/planning-center-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planning-center-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/planning-center/authentication/planning-center-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planning-center-authentication.yml
- group: auth
  href: https://artifacts.apis.io/planning-center/scopes/planning-center-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/planning-center-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/planningcenter
- group: company
  title: ''
  type: Website
  url: https://www.planningcenter.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.planning.center/docs/
- group: commercial
  href: https://artifacts.apis.io/planning-center/plans/planning-center-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planning-center-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/planning-center/rate-limits/planning-center-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planning-center-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/planning-center/finops/planning-center-finops.yml
  title: ''
  type: FinOps
  url: finops/planning-center-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.planningcenter.com/feed
- group: other
  href: https://artifacts.apis.io/planning-center/compliance/planning-center-compliance.yml
  title: ''
  type: Attestations
  url: compliance/planning-center-compliance.yml
coverage:
  checked: '2026-12-10'
  detail: Documentation pages like https://help.planningcenter.com/en/api return HTML/JS shells and no OpenAPI spec.
  evidence:
  - status: error
    url: https://help.planningcenter.com/en/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-03'
description: Planning Center is a suite of church management software products - People, Services, Giving, Groups, Check-Ins, Calendar, Registrations, and Publishing - used by churches to organize their people, plan worship services, process online giving, run small groups, manage attendance and check-in, schedule facilities and events, handle event registrations, and publish sermons. Each product exposes a documented public REST API under a shared base URL (https://api.planningcenteronline.com), authenticated with OAuth 2.0 or a Personal Access Token and returning data in the JSON:API 1.0 format. A Webhooks API delivers create/update/destroy events across the products. The APIs are free to use with a Planning Center account; each product is subscribed to separately.
finops:
- has_sources: true
  method: generated
  name: Planning Center Finops
  primary_unit: ''
  service_category: Church Management Software
  slug: planning-center-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/planning-center.png
jsonld:
- class_count: 4
  name: Planning Center Context
  property_count: 9
  slug: planning-center-context
layout: provider
modified: '2026-07-03'
name: Planning Center
nav: Providers
network: true
overview: 'Planning Center publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Calendar API, Check-Ins API, Giving API, and 6 more. Tagged areas include Church Management, ChMS, Faith, Giving, and Event.


  The Planning Center catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Planning Center''s developer surface includes support, signup flow, pricing, getting-started guide, changelog, authentication, documentation, and 33 more developer resources.'
plans:
- name: Planning Center Plans Pricing
  plan_count: 5
  slug: planning-center-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: Planning Center Rate Limits
  slug: planning-center-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Planning Center API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: planning-center-rules
scopes:
- name: Planning Center Scopes
  scope_count: 8
  slug: planning-center-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.54
      facet: regulatory
      mean: 15.1
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.81
  coverage:
    artifact_dirs: 34
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 53.9
    developer_ergonomics: 65.7
    discoverability: 66.1
    operational_transparency: 47.6
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/planning-center/planning-center-2026-09-02T151416.png
security:
- kind: authentication
  name: Planning Center Authentication
  slug: planning-center-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Planning Center Domain Security
  slug: planning-center-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Planning Center Vulnerability Disclosure
  slug: planning-center-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Planning Center Trust Center
  slug: planning-center-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 4
skills:
- name: planning-center-add-group-member
  slug: planning-center-add-group-member
  url: https://artifacts.apis.io/planning-center/skills/planning-center-add-group-member.md
- name: planning-center-get-plan-details
  slug: planning-center-get-plan-details
  url: https://artifacts.apis.io/planning-center/skills/planning-center-get-plan-details.md
- name: planning-center-giving-create-donation
  slug: planning-center-giving-create-donation
  url: https://artifacts.apis.io/planning-center/skills/planning-center-giving-create-donation.md
- name: planning-center-people-create-and-retrieve
  slug: planning-center-people-create-and-retrieve
  url: https://artifacts.apis.io/planning-center/skills/planning-center-people-create-and-retrieve.md
slug: planning-center
tags:
- Church Management
- ChMS
- Faith
- Giving
- Event
- Scheduling
- People
- Non-Profit
website: https://www.planningcenter.com
---
