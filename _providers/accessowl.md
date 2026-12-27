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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: AccessOwl Agentic Access
  operation_count: 32
  slug: accessowl-agentic-access
  summary_line: 32 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.accessowl.io
  baseurl_source: declared
  description: The access_requests API from AccessOwl, for access_requests.
  name: AccessOwl Access Requests API
  slug: accessowl-access-requests-api
- baseURL: https://app.accessowl.io
  baseurl_source: declared
  description: The access_revocations API from AccessOwl, for access_revocations.
  name: AccessOwl Access Revocations API
  slug: accessowl-access-revocations-api
- baseURL: https://app.accessowl.io
  baseurl_source: declared
  description: The access_states API from AccessOwl, for access_states.
  name: AccessOwl Access States API
  slug: accessowl-access-states-api
- baseURL: https://app.accessowl.io
  baseurl_source: declared
  description: The applications API from AccessOwl, for applications.
  name: AccessOwl Applications API
  slug: accessowl-applications-api
- baseURL: https://app.accessowl.io
  baseurl_source: declared
  description: The policies API from AccessOwl, for policies.
  name: AccessOwl Policies API
  slug: accessowl-policies-api
- baseURL: https://app.accessowl.io
  baseurl_source: declared
  description: The users API from AccessOwl, for users.
  name: AccessOwl Users API
  slug: accessowl-users-api
artifact_total: 22
asyncapis:
- description: ''
  name: Accessowl Webhooks
  slug: accessowl-webhooks
common:
- group: other
  href: https://artifacts.apis.io/accessowl/capabilities/accessowl-capability-edges.yml
  title: AccessOwl Business Capability Map
  type: CapabilityMap
  url: capabilities/accessowl-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/accessowl/vendors/accessowl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/accessowl-vendors.yml
- group: agent
  href: https://artifacts.apis.io/accessowl/agentic-access/accessowl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accessowl-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/accessowl/plans/accessowl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accessowl-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/accessowl/rules/accessowl-rules.yml
  title: ''
  type: Spectral
  url: rules/accessowl-rules.yml
- group: design
  href: https://artifacts.apis.io/accessowl/json-ld/accessowl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/accessowl-context.jsonld
- group: design
  href: https://artifacts.apis.io/accessowl/vocabulary/accessowl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/accessowl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/accessowl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/accessowl/asyncapi/accessowl-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/accessowl-webhooks.yml
- group: design
  href: https://artifacts.apis.io/accessowl/data-model/accessowl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/accessowl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/accessowl/changelog/accessowl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/accessowl-changelog.yml
- group: design
  href: https://artifacts.apis.io/accessowl/conventions/accessowl-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/accessowl-conventions.yml
- group: design
  href: https://artifacts.apis.io/accessowl/conventions/accessowl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accessowl-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.accessowl.com/
- group: auth
  href: https://artifacts.apis.io/accessowl/security/accessowl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/accessowl-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/accessowl/errors/accessowl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accessowl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accessowl/conformance/accessowl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accessowl-conformance.yml
- group: agent
  href: https://artifacts.apis.io/accessowl/llms/accessowl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accessowl-llms.txt
- group: other
  href: https://artifacts.apis.io/accessowl/a2a/accessowl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/accessowl-a2a.yml
- group: auth
  href: https://artifacts.apis.io/accessowl/well-known/accessowl-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/accessowl-www-security.txt
- group: agent
  href: https://artifacts.apis.io/accessowl/well-known/accessowl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accessowl-well-known.yml
- group: other
  href: https://artifacts.apis.io/accessowl/hosts/accessowl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/accessowl-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.accessowl.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accessowl.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.accessowl.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.accessowl.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.accessowl.com/quickstart/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.accessowl.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.accessowl.com/guides/ai/accessowl-skills
- group: docs
  title: ''
  type: APIReference
  url: https://docs.accessowl.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AccessOwl
- group: auth
  href: https://artifacts.apis.io/accessowl/authentication/accessowl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accessowl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/accessowl/security/accessowl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accessowl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accessowl/security/accessowl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accessowl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/accessowl/security/accessowl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accessowl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.accessowl.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/accessowl/accessowl-skills-for-customer
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.accessowl.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.accessowl.io/.well-known/skills/index.json
created: '2026-12-06'
description: AccessOwl is an Access Governance and SaaS management platform that automates user account provisioning, access requests, approvals, reviews, and provides Shadow IT detection. It helps organizations manage permissions across cloud applications, enforce policies, and gain visibility into software usage.
json_schemas:
- name: AccessRequest
  property_count: 14
  slug: accessowl-access-request
- name: Application
  property_count: 24
  slug: accessowl-application
- name: CreateApplication
  property_count: 17
  slug: accessowl-create-application
- name: Policy
  property_count: 9
  slug: accessowl-policy
- name: UpdateApplication
  property_count: 17
  slug: accessowl-update-application
- name: User
  property_count: 17
  slug: accessowl-user
jsonld:
- class_count: 47
  name: Accessowl Context
  property_count: 92
  slug: accessowl-context
layout: provider
modified: '2026-12-06'
name: AccessOwl
nav: Providers
network: true
overview: 'AccessOwl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Access Requests API, Access Revocations API, Access States API, and 3 more. Tagged areas include Company, Access Governance, SaaS Management, Automation, and Shadow IT.


  The AccessOwl catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AccessOwl''s developer surface includes changelog, pricing, engineering blog, getting-started guide, documentation, API reference, authentication, and 32 more developer resources.'
plans:
- name: AccessOwl Plans Pricing
  plan_count: 2
  slug: accessowl-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: AccessOwl API Rules
  rule_count: 64
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 4
  slug: accessowl-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.61
  coverage:
    artifact_dirs: 29
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 52.9
    discoverability: 80.4
    operational_transparency: 35.7
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/accessowl/accessowl-2026-12-08T090841.png
security:
- kind: authentication
  name: AccessOwl Authentication
  slug: accessowl-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AccessOwl Domain Security
  slug: accessowl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AccessOwl Vulnerability Disclosure
  slug: accessowl-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: AccessOwl Trust Center
  slug: accessowl-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: get-users
  slug: accessowl-get-users-skill
  url: https://artifacts.apis.io/accessowl/skills/accessowl-get-users-skill.md
slug: accessowl
tags:
- Company
- Access Governance
- SaaS Management
- Automation
- Shadow IT
website: https://www.accessowl.io/
---
