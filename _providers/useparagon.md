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
    agent_skills: verified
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Paragon Agentic Access
  operation_count: 13
  slug: useparagon-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Prebuilt, LLM-ready actions across connected SaaS providers.
  name: Paragon ActionKit API
  slug: useparagon-actionkit-api
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Authenticated users and connected third-party credentials.
  name: Paragon Connect API
  slug: useparagon-connect-api
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Integrations enabled for a Paragon project.
  name: Paragon Integrations API
  slug: useparagon-integrations-api
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Normalized third-party data ingestion pipelines and records.
  name: Paragon Managed Sync API
  slug: useparagon-managed-sync-api
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Access control checks for ingested data.
  name: Paragon Permissions API
  slug: useparagon-permissions-api
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Passthrough requests to a connected user's third-party API.
  name: Paragon Proxy API
  slug: useparagon-proxy-api
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Authenticated user and connected integration state.
  name: Paragon Users API
  slug: useparagon-users-api
- baseURL: https://zeus.useparagon.com
  baseurl_source: declared
  description: Triggering workflows and checking execution status.
  name: Paragon Workflows API
  slug: useparagon-workflows-api
artifact_total: 41
asyncapis:
- description: ''
  name: Useparagon Webhooks
  slug: useparagon-webhooks
collections:
- collection_type: open
  name: Paragon ActionKit API
  slug: open-useparagon-actionkit-api
- collection_type: open
  name: Paragon ActionKit Connect API
  slug: open-useparagon-connect-api
- collection_type: open
  name: Paragon ActionKit Integrations API
  slug: open-useparagon-integrations-api
- collection_type: open
  name: Paragon ActionKit Managed Sync API
  slug: open-useparagon-managed-sync-api
- collection_type: open
  name: Paragon ActionKit Permissions API
  slug: open-useparagon-permissions-api
- collection_type: open
  name: Paragon ActionKit Proxy API
  slug: open-useparagon-proxy-api
- collection_type: open
  name: Paragon ActionKit Users API
  slug: open-useparagon-users-api
- collection_type: open
  name: Paragon ActionKit Workflows API
  slug: open-useparagon-workflows-api
- collection_type: open
  name: Paragon API
  slug: open-useparagon
common:
- group: design
  href: https://artifacts.apis.io/useparagon/rules/useparagon-rules.yml
  title: ''
  type: Spectral
  url: rules/useparagon-rules.yml
- group: design
  href: https://artifacts.apis.io/useparagon/json-ld/useparagon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/useparagon-context.jsonld
- group: design
  href: https://artifacts.apis.io/useparagon/vocabulary/useparagon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/useparagon-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/useparagon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/useparagon/asyncapi/useparagon-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/useparagon-webhooks.yml
- group: design
  href: https://artifacts.apis.io/useparagon/data-model/useparagon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useparagon-data-model.yml
- group: operate
  href: https://artifacts.apis.io/useparagon/changelog/useparagon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/useparagon-changelog.yml
- group: design
  href: https://artifacts.apis.io/useparagon/conventions/useparagon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/useparagon-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.useparagon.com/security
- group: design
  href: https://artifacts.apis.io/useparagon/errors/useparagon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useparagon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useparagon/conformance/useparagon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useparagon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useparagon/llms/useparagon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useparagon-llms.txt
- group: other
  href: https://artifacts.apis.io/useparagon/a2a/useparagon-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/useparagon-a2a.yml
- group: agent
  href: https://artifacts.apis.io/useparagon/well-known/useparagon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useparagon-well-known.yml
- group: other
  href: https://artifacts.apis.io/useparagon/hosts/useparagon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useparagon-hosts.yml
- group: other
  href: https://artifacts.apis.io/useparagon/vendors/useparagon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useparagon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useparagon.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.useparagon.com/
- group: auth
  title: ''
  type: Security
  url: https://www.useparagon.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useparagon.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.useparagon.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.useparagon.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.useparagon.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.useparagon.com/changelog/product-updates
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.useparagon.com/getting-started/installing-the-connect-sdk
- group: docs
  title: ''
  type: APIReference
  url: https://docs.useparagon.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/useparagon/security/useparagon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/useparagon-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/useparagon/agentic-access/useparagon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/useparagon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/useparagon/security/useparagon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useparagon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/useparagon/authentication/useparagon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useparagon-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/useparagon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/useparagon
- group: company
  title: ''
  type: Website
  url: https://www.useparagon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.useparagon.com/
- group: commercial
  href: https://artifacts.apis.io/useparagon/plans/useparagon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/useparagon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/useparagon/rate-limits/useparagon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/useparagon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/useparagon/finops/useparagon-finops.yml
  title: ''
  type: FinOps
  url: finops/useparagon-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.useparagon.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/useparagon/skills
coverage:
  checked: '2026-12-13'
  detail: Documentation is served via Mintlify and requires JavaScript rendering, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://docs.useparagon.com/llms.txt
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-01'
description: Paragon is an embedded integration platform (embedded iPaaS) that enables B2B SaaS companies to build and ship native, third‑party integrations directly inside their own products. The platform provides a Connect SDK and portal, along with a REST API (Connect API, ActionKit, and Managed Sync), allowing developers to authenticate end users into hundreds of SaaS providers, trigger workflows, run agentic actions, and ingest normalized third‑party data. It powers integration infrastructure for AI agents and SaaS products, helping engineering teams ship integrations ten times faster.
finops:
- has_sources: true
  method: generated
  name: Paragon Finops
  primary_unit: ''
  service_category: Integration Platform
  slug: useparagon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/useparagon.png
json_schemas:
- name: ActionList
  property_count: 1
  slug: useparagon-action-list
- name: ConnectResourceRequest
  property_count: 0
  slug: useparagon-connect-resource-request
- name: ConnectedUser
  property_count: 2
  slug: useparagon-connected-user
- name: CreateSyncRequest
  property_count: 3
  slug: useparagon-create-sync-request
- name: Credential
  property_count: 4
  slug: useparagon-credential
- name: Integration
  property_count: 4
  slug: useparagon-integration
- name: PermissionCheckRequest
  property_count: 3
  slug: useparagon-permission-check-request
- name: PermissionCheckResponse
  property_count: 2
  slug: useparagon-permission-check-response
- name: RecordPage
  property_count: 2
  slug: useparagon-record-page
- name: RunActionRequest
  property_count: 2
  slug: useparagon-run-action-request
- name: RunActionResponse
  property_count: 0
  slug: useparagon-run-action-response
- name: Sync
  property_count: 5
  slug: useparagon-sync
- name: WorkflowExecution
  property_count: 5
  slug: useparagon-workflow-execution
jsonld:
- class_count: 14
  name: Useparagon Context
  property_count: 33
  slug: useparagon-context
layout: provider
modified: '2026-07-01'
name: Paragon
nav: Providers
network: true
overview: 'Paragon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including ActionKit API, Connect API, Integrations API, and 5 more. Tagged areas include Integration, iPaaS, Embedded Integrations, Workflows, and Action Kit.


  The Paragon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Paragon''s developer surface includes changelog, pricing, getting-started guide, API reference, authentication, documentation, engineering blog, and 32 more developer resources.'
plans:
- name: Paragon Plans Pricing
  plan_count: 4
  slug: useparagon-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 4
  name: Paragon Rate Limits
  slug: useparagon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Paragon API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 1
  slug: useparagon-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.2
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 71.5
    developer_ergonomics: 58.6
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/useparagon/useparagon-2026-09-02T165235.png
security:
- kind: authentication
  name: Paragon Authentication
  slug: useparagon-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Paragon Domain Security
  slug: useparagon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Paragon Trust Center
  slug: useparagon-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 1
skills:
- name: permissions
  slug: useparagon-permissions
  url: https://artifacts.apis.io/useparagon/skills/useparagon-permissions.md
slug: useparagon
tags:
- Integration
- iPaaS
- Embedded Integrations
- Workflows
- Action Kit
- Managed Sync
- AI Agents
website: https://www.useparagon.com/
---
