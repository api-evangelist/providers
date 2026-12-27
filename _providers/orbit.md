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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Orbit Agentic Access
  operation_count: 33
  slug: orbit-agentic-access
  summary_line: 33 operations · 15 acting
api_count: 1
apis:
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Activities API from Orbit — 5 operation(s) for activities.
  name: Orbit Activities API
  slug: orbit-activities-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Activity Types API from Orbit — 1 operation(s) for activity types.
  name: Orbit Activity Types API
  slug: orbit-activity-types-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Members API from Orbit — 5 operation(s) for members.
  name: Orbit Members API
  slug: orbit-members-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Notes API from Orbit — 2 operation(s) for notes.
  name: Orbit Notes API
  slug: orbit-notes-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Organizations API from Orbit — 2 operation(s) for organizations.
  name: Orbit Organizations API
  slug: orbit-organizations-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Reports API from Orbit — 1 operation(s) for reports.
  name: Orbit Reports API
  slug: orbit-reports-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Users API from Orbit — 1 operation(s) for users.
  name: Orbit Users API
  slug: orbit-users-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Webhooks API from Orbit — 2 operation(s) for webhooks.
  name: Orbit Webhooks API
  slug: orbit-webhooks-api
- baseURL: https://app.orbit.love/api/v1
  baseurl_source: declared
  description: The Workspaces API from Orbit — 2 operation(s) for workspaces.
  name: Orbit Workspaces API
  slug: orbit-workspaces-api
artifact_total: 78
collections:
- collection_type: open
  name: Orbit Activities API
  slug: open-orbit-activities-api
- collection_type: open
  name: Orbit Activities Activity Types API
  slug: open-orbit-activity-types-api
- collection_type: open
  name: Orbit Activities Members API
  slug: open-orbit-members-api
- collection_type: open
  name: Orbit Activities Notes API
  slug: open-orbit-notes-api
- collection_type: open
  name: Orbit Activities Organizations API
  slug: open-orbit-organizations-api
- collection_type: open
  name: Orbit Activities Reports API
  slug: open-orbit-reports-api
- collection_type: open
  name: Orbit Activities Users API
  slug: open-orbit-users-api
- collection_type: open
  name: Orbit Activities Webhooks API
  slug: open-orbit-webhooks-api
- collection_type: open
  name: Orbit Activities Workspaces API
  slug: open-orbit-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/orbit/rules/orbit-rules.yml
  title: ''
  type: Spectral
  url: rules/orbit-rules.yml
- group: design
  href: https://artifacts.apis.io/orbit/rules/orbit-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/orbit-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/orbit/json-ld/orbit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orbit-context.jsonld
- group: design
  href: https://artifacts.apis.io/orbit/vocabulary/orbit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbit-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orbit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orbit/data-model/orbit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orbit-data-model.yml
- group: design
  href: https://artifacts.apis.io/orbit/errors/orbit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orbit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orbit/conformance/orbit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbit-conformance.yml
- group: other
  href: https://artifacts.apis.io/orbit/hosts/orbit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbit-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbit/vendors/orbit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbit-vendors.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/orbit-love/ruby-orbit-members/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/orbit-love/ruby-orbit-members/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/orbit-love/ruby-orbit-members/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/orbit-love/ruby-orbit-members/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/orbit-love/ruby-orbit-members/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/orbit/agentic-access/orbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orbit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orbit/security/orbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orbit/authentication/orbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://orbit.love/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orbit.love/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/orbit-love
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orbitco
- group: other
  title: ''
  type: X
  url: https://x.com/OrbitModel
- group: company
  title: ''
  type: Blog
  url: https://orbit.love/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://orbit.love/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orbit.love/
- group: commercial
  href: https://artifacts.apis.io/orbit/plans/orbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orbit/rate-limits/orbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbit/finops/orbit-finops.yml
  title: ''
  type: FinOps
  url: finops/orbit-finops.yml
coverage:
  checked: '2026-10-10'
  detail: The provider's documentation pages return HTTP 530 errors and no OpenAPI spec is available on its own domains.
  evidence:
  - status: 301
    url: https://app.orbit.love/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Orbit is a developer relations and community intelligence platform offering a comprehensive RESTful API that enables tracking of member activities, measuring community growth, and managing developer advocates and contributors. The service provides endpoints for activities, members, organizations, notes, reports, and webhooks, allowing seamless integration of community data into internal tools and analytics pipelines. Although Orbit was acquired by Postman in April 2024 and the original platform was discontinued, the API specifications continue to be maintained for legacy integrations, providing developers with reliable access to historical community data and ongoing support for existing implementations.
examples:
- key_count: 1
  name: Orbit Get User 200 Response
  slug: orbit-get-user-200-response
- key_count: 3
  name: Orbit Get Workspace Slug Activities 200 Response
  slug: orbit-get-workspace-slug-activities-200-response
- key_count: 2
  name: Orbit Get Workspace Slug Activities Id 200 Response
  slug: orbit-get-workspace-slug-activities-id-200-response
- key_count: 2
  name: Orbit Get Workspace Slug Activity Types 200 Response
  slug: orbit-get-workspace-slug-activity-types-200-response
- key_count: 3
  name: Orbit Get Workspace Slug Members 200 Response
  slug: orbit-get-workspace-slug-members-200-response
- key_count: 2
  name: Orbit Get Workspace Slug Members Find 200 Response
  slug: orbit-get-workspace-slug-members-find-200-response
- key_count: 2
  name: Orbit Get Workspace Slug Members Member Slug 200 Response
  slug: orbit-get-workspace-slug-members-member-slug-200-response
- key_count: 3
  name: Orbit Get Workspace Slug Members Member Slug Activities 200 Response
  slug: orbit-get-workspace-slug-members-member-slug-activities-200-response
- key_count: 3
  name: Orbit Get Workspace Slug Members Member Slug Notes 200 Response
  slug: orbit-get-workspace-slug-members-member-slug-notes-200-response
- key_count: 2
  name: Orbit Get Workspace Slug Organizations 200 Response
  slug: orbit-get-workspace-slug-organizations-200-response
- key_count: 1
  name: Orbit Get Workspace Slug Organizations Organization Id 200 Response
  slug: orbit-get-workspace-slug-organizations-organization-id-200-response
- key_count: 3
  name: Orbit Get Workspace Slug Organizations Organization Id Activities 200 Response
  slug: orbit-get-workspace-slug-organizations-organization-id-activities-200-response
- key_count: 2
  name: Orbit Get Workspace Slug Organizations Organization Id Members 200 Response
  slug: orbit-get-workspace-slug-organizations-organization-id-members-200-response
- key_count: 1
  name: Orbit Get Workspace Slug Reports 200 Response
  slug: orbit-get-workspace-slug-reports-200-response
- key_count: 2
  name: Orbit Get Workspace Slug Webhooks 200 Response
  slug: orbit-get-workspace-slug-webhooks-200-response
- key_count: 1
  name: Orbit Get Workspace Slug Webhooks Id 200 Response
  slug: orbit-get-workspace-slug-webhooks-id-200-response
- key_count: 2
  name: Orbit Get Workspaces 200 Response
  slug: orbit-get-workspaces-200-response
- key_count: 2
  name: Orbit Get Workspaces Workspace Slug 200 Response
  slug: orbit-get-workspaces-workspace-slug-200-response
- key_count: 2
  name: Orbit Post Workspace Slug Activities 201 Response
  slug: orbit-post-workspace-slug-activities-201-response
- key_count: 2
  name: Orbit Post Workspace Slug Members 200 Response
  slug: orbit-post-workspace-slug-members-200-response
- key_count: 2
  name: Orbit Post Workspace Slug Members 201 Response
  slug: orbit-post-workspace-slug-members-201-response
- key_count: 2
  name: Orbit Post Workspace Slug Members Member Slug Activities 201 Response
  slug: orbit-post-workspace-slug-members-member-slug-activities-201-response
- key_count: 1
  name: Orbit Post Workspace Slug Members Member Slug Identities 201 Response
  slug: orbit-post-workspace-slug-members-member-slug-identities-201-response
- key_count: 1
  name: Orbit Post Workspace Slug Members Member Slug Notes 201 Response
  slug: orbit-post-workspace-slug-members-member-slug-notes-201-response
finops:
- has_sources: false
  method: generated
  name: Orbit Finops
  primary_unit: ''
  service_category: ''
  slug: orbit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orbit.png
json_schemas:
- name: activity_and_identity
  property_count: 2
  slug: orbit-activity-and-identity
- name: Activity And Identity
  property_count: 2
  slug: orbit-activity-and-identity
- name: Custom Activity
  property_count: 10
  slug: orbit-activity
- name: Custom Activity
  property_count: 1
  slug: orbit-activity-with-member
- name: Custom Activity
  property_count: 10
  slug: orbit-activity
- name: Alert
  property_count: 4
  slug: orbit-alert
- name: custom_or_post_activity
  property_count: 0
  slug: orbit-custom-or-post-activity
- name: Custom Or Post Activity
  property_count: 0
  slug: orbit-custom-or-post-activity
- name: Destination
  property_count: 3
  slug: orbit-destination
- name: identity
  property_count: 7
  slug: orbit-identity
- name: Identity
  property_count: 7
  slug: orbit-identity
- name: member_and_identity
  property_count: 2
  slug: orbit-member-and-identity
- name: Member And Identity
  property_count: 2
  slug: orbit-member-and-identity
- name: member
  property_count: 20
  slug: orbit-member
- name: Member
  property_count: 20
  slug: orbit-member
- name: note
  property_count: 1
  slug: orbit-note
- name: Note
  property_count: 1
  slug: orbit-note
- name: organization
  property_count: 8
  slug: orbit-organization
- name: Organization
  property_count: 8
  slug: orbit-organization
- name: Content Activity
  property_count: 1
  slug: orbit-post-activity-with-member
- name: Content Activity
  property_count: 3
  slug: orbit-post-activity
- name: webhook_subscription
  property_count: 7
  slug: orbit-webhook-subscription
- name: Webhook Subscription
  property_count: 7
  slug: orbit-webhook-subscription
jsonld:
- class_count: 12
  name: Orbit Context
  property_count: 40
  slug: orbit-context
layout: provider
modified: '2026-06-13'
name: Orbit
nav: Providers
network: true
overview: 'Orbit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Activities API, Activity Types API, Members API, and 6 more. Tagged areas include Developer Relations, Community Intelligence, Dev Rel, Community Management, and Member Tracking.


  The Orbit catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Orbit''s developer surface includes authentication, documentation, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Orbit Plans Pricing
  plan_count: 3
  slug: orbit-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Orbit Rate Limits
  slug: orbit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Orbit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: orbit-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Orbit API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: orbit-rules
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 29
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/orbit/orbit-2026-08-17T124255.png
security:
- kind: authentication
  name: Orbit Authentication
  slug: orbit-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Orbit Domain Security
  slug: orbit-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: orbit-create-member-activity
  slug: orbit-create-member-activity
  url: https://artifacts.apis.io/orbit/skills/orbit-create-member-activity.md
- name: orbit-create-or-update-member-and-add-identity
  slug: orbit-create-or-update-member-and-add-identity
  url: https://artifacts.apis.io/orbit/skills/orbit-create-or-update-member-and-add-identity.md
- name: orbit-create-webhook
  slug: orbit-create-webhook
  url: https://artifacts.apis.io/orbit/skills/orbit-create-webhook.md
- name: orbit-notes-management
  slug: orbit-notes-management
  url: https://artifacts.apis.io/orbit/skills/orbit-notes-management.md
slug: orbit
tags:
- Developer Relations
- Community Intelligence
- Dev Rel
- Community Management
- Member Tracking
- Community Analytics
- Open Source
- Developer Engagement
- Defunct
website: https://orbit.love/
---
