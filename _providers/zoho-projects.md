---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://projects.zoho.com
  baseurl_source: declared
  description: REST API for Zoho Projects that enables developers to programmatically manage projects, tasks, milestones, bugs, time logs, documents, forums, and user collaboration. Supports OAuth 2.0 authentication
  name: Zoho Projects API
  slug: zoho-projects-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/zoho-projects/capabilities/zoho-projects-capability-edges.yml
  title: Zoho Projects Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-projects-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zoho-projects/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-projects/rules/zoho-projects-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-projects-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-projects/json-ld/zoho-projects-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-projects-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-projects/vocabulary/zoho-projects-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-projects-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-projects/data-model/zoho-projects-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-projects-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoho-projects/conventions/zoho-projects-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-projects-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: auth
  href: https://artifacts.apis.io/zoho-projects/authentication/zoho-projects-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-projects-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-projects/scopes/zoho-projects-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-projects-scopes.yml
- group: operate
  href: https://artifacts.apis.io/zoho-projects/lifecycle/zoho-projects-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/zoho-projects-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-projects/lifecycle/zoho-projects-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-projects-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-projects/errors/zoho-projects-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-projects-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zoho-projects/conformance/zoho-projects-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-projects-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-projects/llms/zoho-projects-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-projects-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-projects/well-known/zoho-projects-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-projects-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-projects/well-known/zoho-projects-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-projects-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-projects/hosts/zoho-projects-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-projects-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-projects/integrations/zoho-projects-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-projects-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-projects/vendors/zoho-projects-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-projects-vendors.yml
- group: build
  href: https://artifacts.apis.io/zoho-projects/packages/zoho-projects-packages.yml
  title: ''
  type: SDKs
  url: packages/zoho-projects-packages.yml
- group: build
  href: https://artifacts.apis.io/zoho-projects/packages/zoho-projects-packages.yml
  title: ''
  type: Packages
  url: packages/zoho-projects-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: auth
  href: https://artifacts.apis.io/zoho-projects/security/zoho-projects-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-projects-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-projects/security/zoho-projects-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-projects-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/projects/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/projects/help/rest-api/zohoprojectsapi.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/products/zohocorp-zoho-projects/
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/projects/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/projects/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoho.com
- group: other
  title: ''
  type: X
  url: https://x.com/ZohoProjects
- group: commercial
  href: https://artifacts.apis.io/zoho-projects/plans/zoho-projects-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-projects-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-projects/rate-limits/zoho-projects-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-projects-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-projects/finops/zoho-projects-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-projects-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zoho/zohoprojects-agentskills
created: '2026-06-13'
description: Zoho Projects is a cloud-based project management platform with a REST API for managing projects, tasks, milestones, bugs, time logs, forums, documents, and team collaboration. The API enables developers to integrate project data, automate workflows, and build applications on top of Zoho Projects using OAuth 2.0 authentication.
finops:
- has_sources: false
  method: generated
  name: Zoho Projects Finops
  primary_unit: ''
  service_category: ''
  slug: zoho-projects-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-projects.png
json_schemas:
- name: PatchApiV3PortalPortalIdProjectsExportExportIdRequest
  property_count: 12
  slug: zoho-projects-patch-api-v3-portal-portal-id-projects-export-export-id-request
- name: PatchApiV3PortalPortalIdProjectsProjectidRequest
  property_count: 17
  slug: zoho-projects-patch-api-v3-portal-portal-id-projects-projectid-request
- name: PatchApiV3PortalPortalIdSettingsTimelogRequest
  property_count: 20
  slug: zoho-projects-patch-api-v3-portal-portal-id-settings-timelog-request
- name: PostApiV3PortalPortalIdProjectsExportRequest
  property_count: 13
  slug: zoho-projects-post-api-v3-portal-portal-id-projects-export-request
- name: PostApiV3PortalPortalIdProjectsProjectidBulkTasksRequest
  property_count: 2
  slug: zoho-projects-post-api-v3-portal-portal-id-projects-projectid-bulk-tasks-request
- name: PostApiV3PortalPortalIdProjectsRequest
  property_count: 15
  slug: zoho-projects-post-api-v3-portal-portal-id-projects-request
jsonld:
- class_count: 120
  name: Zoho Projects Context
  property_count: 127
  slug: zoho-projects-context
layout: provider
modified: '2026-06-13'
name: Zoho Projects
nav: Providers
network: true
overview: 'Zoho Projects is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, Task, Milestones, Bug Tracking, and Time Tracking.


  The Zoho Projects catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zoho Projects'' developer surface includes authentication, support, signup flow, getting-started guide, documentation, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Zoho Projects Plans Pricing
  plan_count: 4
  slug: zoho-projects-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Zoho Projects Rate Limits
  slug: zoho-projects-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Zoho Projects API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: zoho-projects-rules
scopes:
- name: Zoho Projects Scopes
  scope_count: 4
  slug: zoho-projects-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 51.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.46
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 59.5
  previous_composite: 55.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zoho-projects/zoho-projects-2026-06-20T201947.png
security:
- kind: authentication
  name: Zoho Projects Authentication
  slug: zoho-projects-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zoho Projects Domain Security
  slug: zoho-projects-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Projects Vulnerability Disclosure
  slug: zoho-projects-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: zoho-projects-create-task-in-project
  slug: zoho-projects-create-task-in-project
  url: https://artifacts.apis.io/zoho-projects/skills/zoho-projects-create-task-in-project.md
- name: zoho-projects-review-time-logs
  slug: zoho-projects-review-time-logs
  url: https://artifacts.apis.io/zoho-projects/skills/zoho-projects-review-time-logs.md
slug: zoho-projects
tags:
- Project Management
- Task
- Milestones
- Bug Tracking
- Time Tracking
- Team Collaboration
- Gantt Charts
- Timesheets
- Forums
- Documents
website: https://www.zoho.com/projects/
---
