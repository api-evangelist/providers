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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Documentation for the @featureflip/mcp server, a local stdio process run via npx that calls the Management API on your behalf using a bearer token.
  name: MCP Server (local)
  slug: mcp-server-local
- baseURL: https://eval.featureflip.io
  baseurl_source: contract
  description: Client SDK endpoints for browser-side feature flag evaluation. All endpoints require a valid Client SDK key passed via the Authorization header. Unlike server SDK endpoints, these evaluate flags serve
  name: Featureflip Client SDK API
  phrasing_intents:
  - id: postV1ClientEvaluate
    intent: Evaluate all client flags for a user
    question: How do I get the values of every client-visible flag for a user?
  - id: postV1ClientIdentify
    intent: Re-identify a user after login
    question: How do I re-evaluate flags for a user after they log in?
  - id: getV1ClientStream
    intent: Open a real-time flag update stream
    question: How do I get real-time updates of client flags in a browser?
  phrasing_ops: 3
  slug: featureflip-client-sdk-api
- baseURL: https://api.featureflip.io
  baseurl_source: declared
  description: Environments within a resolved organization + project — one level deeper than ProjectsController. Every route here carries `{org}`, so ResolveTenantFilter has already resolved + access-checked it befo
  name: Featureflip Environments API
  phrasing_intents:
  - id: postApiV1OrgsByOrgProjectsByProjectEnvironments
    intent: Create an environment in a project
    question: How do I add a new environment to a project?
  - id: getApiV1OrgsByOrgProjectsByProjectEnvironments
    intent: List environments in a project
    question: What environments exist in my project?
  - id: getApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnv
    intent: Get an environment in a project
    question: How do I look up one environment by its key?
  - id: putApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnv
    intent: Rename or recolor an environment
    question: How do I rename an existing environment?
  - id: deleteApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnv
    intent: Delete an environment
    question: How do I remove an environment from a project?
  phrasing_ops: 5
  slug: featureflip-environments-api
- baseURL: https://api.featureflip.io
  baseurl_source: declared
  description: 'Feature flags within a resolved organization + project — mirrors EnvironmentsController''s resolve-then-dispatch shape one level deeper. `{project}` is resolved key-or-guid, scoped to the resolved org '
  name: Featureflip Feature Flags API
  phrasing_intents:
  - id: postApiV1OrgsByOrgProjectsByProjectFlags
    intent: Create a feature flag
    question: How do I create a new boolean feature flag?
  - id: getApiV1OrgsByOrgProjectsByProjectFlags
    intent: List feature flags in a project
    question: Which feature flags are defined in my project?
  - id: getApiV1OrgsByOrgProjectsByProjectFlagsRemovalCandidates
    intent: List flags ready for removal
    question: Which flags are no longer used and safe to delete?
  - id: getApiV1OrgsByOrgProjectsByProjectFlagsByFlag
    intent: Get a feature flag
    question: What are the details of one feature flag?
  - id: putApiV1OrgsByOrgProjectsByProjectFlagsByFlag
    intent: Rename or retag a feature flag
    question: How do I rename a feature flag?
  - id: deleteApiV1OrgsByOrgProjectsByProjectFlagsByFlag
    intent: Delete a feature flag
    question: How do I delete a feature flag?
  - id: putApiV1OrgsByOrgProjectsByProjectFlagsByFlagExpiry
    intent: Set a flag's advisory expiry date
    question: How do I set an expiry date on a feature flag?
  - id: deleteApiV1OrgsByOrgProjectsByProjectFlagsByFlagExpiry
    intent: Remove a flag's expiry date
    question: How do I stop a flag from being removed automatically at a set date?
  phrasing_ops: 30
  slug: featureflip-feature-flags-api
- baseURL: https://api.featureflip.io
  baseurl_source: declared
  description: 'The caller''s own identity. This route has no `{org}` segment, so ResolveTenantFilter is a pass-through here — the caller is read entirely from the authenticated principal (via GetCurrentUserQuery for '
  name: Featureflip Me API
  phrasing_intents:
  - id: getApiV1Me
    intent: Get my own identity
    question: Who am I logged in as in Featureflip?
  phrasing_ops: 1
  slug: featureflip-me-api
- baseURL: https://api.featureflip.io
  baseurl_source: declared
  description: The caller's organizations. `List` has no `{org}` segment (pass-through tenant filter) and dispatches ListOrganizationsQuery, which already scopes to the caller's own memberships. `Get` carries `{org}
  name: Featureflip Organizations API
  phrasing_intents:
  - id: getApiV1Orgs
    intent: List my organizations
    question: Which Featureflip organizations do I belong to?
  - id: getApiV1OrgsByOrg
    intent: Get one of my organizations
    question: How do I look up an organization by slug or ID?
  phrasing_ops: 2
  slug: featureflip-organizations-api
- baseURL: https://api.featureflip.io
  baseurl_source: declared
  description: Projects within a resolved organization. Every route here carries `{org}`, so ResolveTenantFilter has already resolved + access-checked it before any action runs — dispatched commands/queries always u
  name: Featureflip Projects API
  phrasing_intents:
  - id: postApiV1OrgsByOrgProjects
    intent: Create a feature flag project
    question: How do I create a new feature flag project?
  - id: getApiV1OrgsByOrgProjects
    intent: List projects in an organization
    question: Which feature flag projects exist in my organization?
  - id: getApiV1OrgsByOrgProjectsByProject
    intent: Get a feature flag project
    question: What are the details of one project in my organization?
  - id: putApiV1OrgsByOrgProjectsByProject
    intent: Rename or redescribe a project
    question: Can I rename an existing feature flag project?
  - id: deleteApiV1OrgsByOrgProjectsByProject
    intent: Delete a feature flag project
    question: How do I delete a feature flag project?
  - id: putApiV1OrgsByOrgProjectsByProjectDefaultFlagLifetime
    intent: Set a project's default flag lifetime
    question: How do I make flags in a project expire automatically after a set number of days?
  - id: getApiV1OrgsByOrgProjectsByProjectDefaultFlagLifetimeImpact
    intent: Preview the impact of a default flag lifetime
    question: How many flags would expire if I set a default flag lifetime?
  phrasing_ops: 7
  slug: featureflip-projects-api
- baseURL: https://api.featureflip.io
  baseurl_source: declared
  description: SDK keys within a resolved organization + project + environment — one level deeper than EnvironmentsController. Every action resolves `{project}` (key-or-guid, scoped to the resolved org, with the ser
  name: Featureflip SDK Keys API
  phrasing_intents:
  - id: postApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnvSdkKeys
    intent: Create an SDK key
    question: How do I generate a new client-side SDK key for my environment?
  - id: getApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnvSdkKeys
    intent: List SDK keys in an environment
    question: Which client-side and server-side SDK keys exist in my environment?
  - id: getApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnvSdkKeysBySdkKey
    intent: Get an SDK key
    question: What type and name does a specific SDK key have?
  - id: putApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnvSdkKeysBySdkKey
    intent: Rename or redescribe an SDK key
    question: Can I rename an existing SDK key?
  - id: postApiV1OrgsByOrgProjectsByProjectEnvironmentsByEnvSdkKeysBySdkKeyRevoke
    intent: Revoke an SDK key
    question: How do I disable a leaked SDK key?
  phrasing_ops: 5
  slug: featureflip-sdk-keys-api
- baseURL: https://eval.featureflip.io
  baseurl_source: contract
  description: SDK endpoints for feature flag evaluation and configuration retrieval. All endpoints require a valid SDK key passed via the Authorization header.
  name: Featureflip Server SDK API
  phrasing_intents:
  - id: getV1SdkFlags
    intent: List all feature flags for the SDK
    question: Which feature flags are available to my client app?
  - id: getV1SdkFlagsByKey
    intent: Get one feature flag by key
    question: How do I read a single flag value for my app?
  - id: postV1SdkEvaluate
    intent: Evaluate a flag for a context
    question: How do I check whether a flag is on for a user or device?
  - id: postV1SdkEvents
    intent: Record SDK events
    question: How do I send usage events from my app for analytics?
  - id: getV1SdkStream
    intent: Stream real-time flag updates
    question: Can my app get flag changes as they happen?
  phrasing_ops: 5
  slug: featureflip-server-sdk-api
- baseURL: https://api.featureflip.io
  baseurl_source: declared
  description: 'User segments within a resolved organization + project — mirrors EnvironmentsController''s resolve-then-dispatch shape one level deeper. `{project}` is resolved key-or-guid, scoped to the resolved org '
  name: Featureflip User Segments API
  phrasing_intents:
  - id: postApiV1OrgsByOrgProjectsByProjectSegments
    intent: Create a user segment
    question: How do I define a new user segment, like by email domain?
  - id: getApiV1OrgsByOrgProjectsByProjectSegments
    intent: List user segments in a project
    question: Which user segments are defined in my FeatureFlip project?
  - id: getApiV1OrgsByOrgProjectsByProjectSegmentsBySegment
    intent: Get a user segment
    question: What conditions does a particular user segment use?
  - id: putApiV1OrgsByOrgProjectsByProjectSegmentsBySegment
    intent: Update a user segment
    question: Can I change the conditions of an existing segment?
  - id: deleteApiV1OrgsByOrgProjectsByProjectSegmentsBySegment
    intent: Delete a user segment
    question: How do I remove a user segment I no longer target?
  phrasing_ops: 5
  slug: featureflip-user-segments-api
- baseURL: https://featureflip.io/docs/integrations/mcp/
  baseurl_source: declared
  description: 'Manage outbound webhook subscriptions: where configuration-change events are sent, which events and projects they cover, their signing secrets, and their delivery log.'
  name: Featureflip Webhooks API
  phrasing_intents:
  - id: getApiV1OrgsByOrgWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my organization?
  - id: postApiV1OrgsByOrgWebhooks
    intent: Create a webhook subscription
    question: How do I send flag changes to my own endpoint over HTTP?
  - id: getApiV1OrgsByOrgWebhooksEventTypes
    intent: List webhook event types
    question: What event types can a webhook subscription filter on?
  - id: getApiV1OrgsByOrgWebhooksById
    intent: Get a webhook subscription
    question: What URL and event types does a specific webhook subscription use?
  - id: putApiV1OrgsByOrgWebhooksById
    intent: Replace a webhook subscription
    question: How do I change the URL or event types of an existing webhook?
  - id: deleteApiV1OrgsByOrgWebhooksById
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending flag changes entirely?
  - id: postApiV1OrgsByOrgWebhooksByIdSecrets
    intent: Add a new signing secret to a webhook
    question: How do I rotate the signing secret on a webhook without dropping deliveries?
  - id: deleteApiV1OrgsByOrgWebhooksByIdSecretsBySecretId
    intent: Retire a webhook signing secret
    question: How do I retire an old signing secret on a webhook?
  phrasing_ops: 11
  slug: featureflip-webhooks-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/featureflip/capabilities/featureflip-capability-edges.yml
  title: Featureflip Business Capability Map
  type: CapabilityMap
  url: capabilities/featureflip-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/featureflip/overlays/featureflip-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/featureflip-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/featureflip/overlays/featureflip-evaluation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/featureflip-evaluation-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://featureflip.io/
- group: auth
  href: https://artifacts.apis.io/featureflip/authentication/featureflip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/featureflip-authentication.yml
- group: auth
  href: https://artifacts.apis.io/featureflip/security/featureflip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/featureflip-domain-security.yml
- group: build
  href: https://artifacts.apis.io/featureflip/packages/featureflip-packages.yml
  title: ''
  type: Packages
  url: packages/featureflip-packages.yml
- group: build
  href: https://artifacts.apis.io/featureflip/packages/featureflip-packages.yml
  title: ''
  type: SDKs
  url: packages/featureflip-packages.yml
- group: design
  href: https://artifacts.apis.io/featureflip/conventions/featureflip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/featureflip-conventions.yml
- group: design
  href: https://artifacts.apis.io/featureflip/conventions/featureflip-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/featureflip-conventions.yml
- group: operate
  href: https://artifacts.apis.io/featureflip/rate-limits/featureflip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/featureflip-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/featureflip/plans/featureflip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/featureflip-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/featureflip/changelog/featureflip-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/featureflip-changelog.yml
- group: design
  href: https://artifacts.apis.io/featureflip/lifecycle/featureflip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/featureflip-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/featureflip/errors/featureflip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/featureflip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/featureflip/data-model/featureflip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/featureflip-data-model.yml
- group: design
  href: https://artifacts.apis.io/featureflip/conformance/featureflip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/featureflip-conformance.yml
- group: agent
  href: https://artifacts.apis.io/featureflip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/featureflip/rules/featureflip-spectral.yaml
  title: ''
  type: Rules
  url: rules/featureflip-spectral.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://featureflip.io/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://featureflip.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://featureflip.io/docs/quickstart/javascript/
- group: commercial
  title: ''
  type: Pricing
  url: https://featureflip.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://featureflip.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://featureflip.io/contact/
- group: start
  title: ''
  type: SignUp
  url: https://app.featureflip.io/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/canopy-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://featureflip.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://featureflip.io/privacy/
- group: commercial
  href: https://artifacts.apis.io/featureflip/terms/featureflip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/featureflip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/featureflip/privacy/featureflip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/featureflip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/featureflip/eligibility/featureflip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/featureflip-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/featureflip/data-license/featureflip-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/featureflip-data-license.yml
created: '2026-09-12'
description: Feature flag platform with automated dead-flag cleanup (via a GitHub Action), flat pricing, and API-first, agent-native surfaces. Exposes a Management REST API and a high-performance Evaluation API, both with public OpenAPI contracts, plus official SDKs for 13 languages, OpenFeature providers, a Terraform provider, and a local MCP server.
finops:
- has_sources: true
  method: derived
  name: Featureflip Finops
  primary_unit: subscription
  service_category: ''
  slug: featureflip-finops
  template: false
layout: provider
mcp_servers:
- description: Local Model Context Protocol server that lets AI agents (Claude Code, Cursor, etc.) manage Featureflip flags by calling the Management API on the caller's behalf. It manages flag configuration; it doe
  name: Featureflip MCP Server
  slug: featureflip-mcp-server
modified: '2026-09-13'
name: Featureflip
nav: Providers
network: true
overview: 'Featureflip publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Client SDK API, Environments API, Feature Flags API, and 8 more. Tagged areas include Feature Flags, Feature Management, feature flag cleanup, Progressive Delivery, and Experimentation.


  The Featureflip catalog on APIs.io includes 1 Spectral governance ruleset.


  Featureflip''s developer surface includes authentication, changelog, documentation, getting-started guide, pricing, engineering blog, support, and 26 more developer resources.'
plans:
- name: Featureflip Plans Pricing
  plan_count: 8
  slug: featureflip-plans-pricing
- name: Featureflip Price Estimates
  plan_count: 0
  slug: featureflip-price-estimates
random_paper: 15
rate_limits:
- limit_count: 0
  name: Featureflip Rate Limits
  slug: featureflip-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Featureflip — spectral rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: featureflip-spectral
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.24
  coverage:
    artifact_dirs: 35
    catalog_earned: 51.3
    catalog_earned_first_party: 12.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 64.5
    discoverability: 68.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/featureflip/featureflip-2026-10-11T104418.png
security:
- kind: authentication
  name: Featureflip Authentication
  slug: featureflip-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Featureflip Domain Security
  slug: featureflip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dead-flag-cleanup
  slug: featureflip-dead-flag-cleanup
  url: https://artifacts.apis.io/featureflip/skills/featureflip-dead-flag-cleanup.md
- name: progressive-rollout
  slug: featureflip-progressive-rollout
  url: https://artifacts.apis.io/featureflip/skills/featureflip-progressive-rollout.md
- name: targeting-rule
  slug: featureflip-targeting-rule
  url: https://artifacts.apis.io/featureflip/skills/featureflip-targeting-rule.md
slug: featureflip
tags:
- Feature Flags
- Feature Management
- feature flag cleanup
- Progressive Delivery
- Experimentation
- feature flags as code
- OpenFeature
- MCP
- Developer Tools
- DevOps/CI-CD
website: https://featureflip.io/
---
