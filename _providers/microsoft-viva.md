---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 51
  human_in_the_loop: 0
  name: Microsoft Viva Agentic Access
  operation_count: 123
  slug: microsoft-viva-agentic-access
  summary_line: 123 operations · 51 acting
api_count: 1
apis:
- description: Viva Connections provides a personalized employee experience gateway built on SharePoint. Developers can create custom dashboard cards using Adaptive Card Extensions (ACEs) in the SharePoint Framework
  name: Viva Connections API
  slug: connections-api
- description: The Viva Learning API through Microsoft Graph enables integration of third-party learning content providers with Microsoft Viva Learning. Developers can register learning providers, sync course catalo
  name: Viva Learning API
  slug: learning-api
- description: Viva Insights provides data-driven insights about work patterns and collaboration habits. The API surfaces analytics about meeting time, focus hours, collaboration patterns, and wellbeing metrics to h
  name: Viva Insights API
  slug: insights-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The employeeExperience.community API from Microsoft Viva — 12 operation(s) for employeeexperience.community.
  name: Microsoft Viva Employee Experience.community API
  slug: microsoft-viva-employeeexperience-community-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The employeeExperience.employeeExperience API from Microsoft Viva — 1 operation(s) for employeeexperience.employeeexperience.
  name: Microsoft Viva Employee Experience.employee Experience API
  slug: microsoft-viva-employeeexperience-employeeexperience-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The employeeExperience.engagementAsyncOperation API from Microsoft Viva — 2 operation(s) for employeeexperience.engagementasyncoperation.
  name: Microsoft Viva Employee Experience.engagement Async Operation API
  slug: microsoft-viva-employeeexperience-engagementasyncoperation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The employeeExperience.engagementRole API from Microsoft Viva — 9 operation(s) for employeeexperience.engagementrole.
  name: Microsoft Viva Employee Experience.engagement Role API
  slug: microsoft-viva-employeeexperience-engagementrole-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The employeeExperience.learningCourseActivity API from Microsoft Viva — 4 operation(s) for employeeexperience.learningcourseactivity.
  name: Microsoft Viva Employee Experience.learning Course Activity API
  slug: microsoft-viva-employeeexperience-learningcourseactivity-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The employeeExperience.learningProvider API from Microsoft Viva — 11 operation(s) for employeeexperience.learningprovider.
  name: Microsoft Viva Employee Experience.learning Provider API
  slug: microsoft-viva-employeeexperience-learningprovider-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.employeeExperienceUser API from Microsoft Viva — 15 operation(s) for me.employeeexperienceuser.
  name: Microsoft Viva Me.employee Experience User API
  slug: microsoft-viva-me-employeeexperienceuser-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.employeeExperienceUser API from Microsoft Viva — 15 operation(s) for users.employeeexperienceuser.
  name: Microsoft Viva Users.employee Experience User API
  slug: microsoft-viva-users-employeeexperienceuser-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/microsoft-viva/capabilities/microsoft-viva-capability-edges.yml
  title: Microsoft Viva Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-viva-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-viva/agentic-access/microsoft-viva-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-viva-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/microsoft-viva/rules/microsoft-viva-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-viva-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-viva/json-ld/microsoft-viva-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-viva-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-viva/vocabulary/microsoft-viva-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-viva-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-viva/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-viva/data-model/microsoft-viva-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-viva-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-viva/conventions/microsoft-viva-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-viva-conventions.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-viva/authentication/microsoft-viva-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-viva-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-viva/scopes/microsoft-viva-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-viva-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.microsoft/
- group: design
  href: https://artifacts.apis.io/microsoft-viva/lifecycle/microsoft-viva-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-viva-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-viva/errors/microsoft-viva-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-viva-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-viva/conformance/microsoft-viva-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-viva-conformance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-viva/overlays/microsoft-viva-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-viva-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/microsoft-viva/llms/microsoft-viva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-viva-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-viva/well-known/microsoft-viva-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-viva-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-viva/well-known/microsoft-viva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-viva-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-viva/hosts/microsoft-viva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-viva-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft-viva/vendors/microsoft-viva-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-viva-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-viva/packages/microsoft-viva-packages.yml
  title: ''
  type: SDKs
  url: packages/microsoft-viva-packages.yml
- group: build
  href: https://artifacts.apis.io/microsoft-viva/packages/microsoft-viva-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-viva-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/en-us/microsoft-viva/pricing
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/azurenetworkingblog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: auth
  href: https://artifacts.apis.io/microsoft-viva/security/microsoft-viva-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-viva-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-viva/plans/microsoft-viva-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-viva-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-viva/rate-limits/microsoft-viva-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-viva-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-viva/finops/microsoft-viva-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-viva-finops.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-viva/security/microsoft-viva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-viva-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoft
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-viva
- group: start
  title: ''
  type: Portal
  url: https://www.microsoft365.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-viva
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/viva/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-viva/terms/microsoft-viva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-viva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-viva/privacy/microsoft-viva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-viva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-viva/eligibility/microsoft-viva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-viva-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-viva/ai-preferences/microsoft-viva-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-viva-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-viva/data-license/microsoft-viva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-viva-data-license.yml
created: '2024-01-01'
description: Microsoft Viva is an employee experience platform built on Microsoft 365 and Teams. It provides APIs for Viva Connections, Viva Learning, and Viva Insights to integrate employee experience capabilities into custom applications.
finops:
- has_sources: false
  method: generated
  name: Microsoft Viva Finops
  primary_unit: request
  service_category: API
  slug: microsoft-viva-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-viva.png
json_schemas:
- name: microsoft.graph.community
  property_count: 8
  slug: microsoft-viva-microsoft-graph-community
- name: employeeExperience
  property_count: 6
  slug: microsoft-viva-microsoft-graph-employee-experience
- name: microsoft.graph.employeeExperienceUser
  property_count: 4
  slug: microsoft-viva-microsoft-graph-employee-experience-user
- name: microsoft.graph.engagementAsyncOperation
  property_count: 9
  slug: microsoft-viva-microsoft-graph-engagement-async-operation
- name: microsoft.graph.engagementRoleMember
  property_count: 5
  slug: microsoft-viva-microsoft-graph-engagement-role-member
- name: microsoft.graph.engagementRole
  property_count: 4
  slug: microsoft-viva-microsoft-graph-engagement-role
- name: microsoft.graph.group
  property_count: 70
  slug: microsoft-viva-microsoft-graph-group
- name: microsoft.graph.learningContent
  property_count: 20
  slug: microsoft-viva-microsoft-graph-learning-content
- name: microsoft.graph.learningCourseActivity
  property_count: 8
  slug: microsoft-viva-microsoft-graph-learning-course-activity
- name: microsoft.graph.learningProvider
  property_count: 10
  slug: microsoft-viva-microsoft-graph-learning-provider
- name: mailboxSettings
  property_count: 10
  slug: microsoft-viva-microsoft-graph-mailbox-settings
- name: microsoft.graph.user
  property_count: 132
  slug: microsoft-viva-microsoft-graph-user
jsonld:
- class_count: 2
  name: Microsoft Viva Context
  property_count: 14
  slug: microsoft-viva-context
layout: provider
modified: '2026-04-28'
name: Microsoft Viva
nav: Providers
network: true
overview: 'Microsoft Viva publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Employee Experience.community API, Employee Experience.employee Experience API, Employee Experience.engagement Async Operation API, and 8 more. Tagged areas include Employee Experience, Insights, Learning, Microsoft, and Microsoft 365.


  The Microsoft Viva catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft Viva''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, developer portal, documentation, and 40 more developer resources.'
plans:
- name: Microsoft Viva Plans Pricing
  plan_count: 4
  slug: microsoft-viva-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Microsoft Viva Rate Limits
  slug: microsoft-viva-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Microsoft Viva API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 4
  slug: microsoft-viva-rules
scopes:
- name: Microsoft Viva Scopes
  scope_count: 3
  slug: microsoft-viva-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 57.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.84
  coverage:
    artifact_dirs: 38
    catalog_earned: 74.8
    catalog_earned_first_party: 20.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 54.8
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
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
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/microsoft-viva/microsoft-viva-2026-06-20T185542.png
security:
- kind: authentication
  name: Microsoft Viva Authentication
  slug: microsoft-viva-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Microsoft Viva Domain Security
  slug: microsoft-viva-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Viva Vulnerability Disclosure
  slug: microsoft-viva-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: microsoft-viva-manage-engage-community
  slug: microsoft-viva-manage-engage-community
  url: https://artifacts.apis.io/microsoft-viva/skills/microsoft-viva-manage-engage-community.md
- name: microsoft-viva-register-learning-provider
  slug: microsoft-viva-register-learning-provider
  url: https://artifacts.apis.io/microsoft-viva/skills/microsoft-viva-register-learning-provider.md
- name: microsoft-viva-report-course-activity
  slug: microsoft-viva-report-course-activity
  url: https://artifacts.apis.io/microsoft-viva/skills/microsoft-viva-report-course-activity.md
slug: microsoft-viva
tags:
- Employee Experience
- Insights
- Learning
- Microsoft
- Microsoft 365
website: https://www.microsoft.com/en-us/microsoft-viva
---
