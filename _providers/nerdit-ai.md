---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 12
  name: Nerdit Agentic Access
  operation_count: 172
  slug: nerdit-ai-agentic-access
  summary_line: 172 operations · 89 acting · 12 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: Deletion of the signed-in account.
  name: Nerdit Account API
  slug: nerdit-ai-account-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: The signed-in account's own cloud-audit trail.
  name: Nerdit Audit API
  slug: nerdit-ai-audit-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: Reserved /api/auth product boundary.
  name: Nerdit Auth API
  slug: nerdit-ai-auth-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: The billing API from Nerdit — 4 operation(s) for billing.
  name: Nerdit Billing API
  slug: nerdit-ai-billing-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: The email API from Nerdit — 1 operation(s) for email.
  name: Nerdit Email API
  slug: nerdit-ai-email-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: GitHub App installations bound to the signed-in account.
  name: Nerdit GitHub API
  slug: nerdit-ai-github-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: Role liveness and readiness probes.
  name: Nerdit Health API
  slug: nerdit-ai-health-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: Reserved /api/link product boundary.
  name: Nerdit Link API
  slug: nerdit-ai-link-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: Node linking, status projection, and unlink.
  name: Nerdit Nodes API
  slug: nerdit-ai-nodes-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: MCP authorization consent for the signed-in person.
  name: Nerdit OAuth API
  slug: nerdit-ai-oauth-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: The projects API from Nerdit — 4 operation(s) for projects.
  name: Nerdit Projects API
  slug: nerdit-ai-projects-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: The replace API from Nerdit — 6 operation(s) for replace.
  name: Nerdit Replace API
  slug: nerdit-ai-replace-api
- baseURL: https://app.nerdit.ai
  baseurl_source: declared
  description: Credential inventory and revocation.
  name: Nerdit Security API
  slug: nerdit-ai-security-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/nerdit-ai/capabilities/nerdit-ai-capability-edges.yml
  title: Nerdit Business Capability Map
  type: CapabilityMap
  url: capabilities/nerdit-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nerdit-ai/agentic-access/nerdit-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nerdit-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nerdit-ai/plans/nerdit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nerdit-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nerdit-ai/rules/nerdit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nerdit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nerdit-ai/json-ld/nerdit-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nerdit-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nerdit-ai/vocabulary/nerdit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nerdit-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nerdit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nerdit-ai/data-model/nerdit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nerdit-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/nerdit-ai/conventions/nerdit-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nerdit-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/nerdit-ai/conventions/nerdit-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nerdit-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nerdit-ai/authentication/nerdit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nerdit-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/nerdit-ai/errors/nerdit-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nerdit-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nerdit-ai/conformance/nerdit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nerdit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nerdit-ai/llms/nerdit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nerdit-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/nerdit-ai/a2a/nerdit-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nerdit-ai-a2a.yml
- group: other
  href: https://artifacts.apis.io/nerdit-ai/hosts/nerdit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nerdit-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nerdit-ai/vendors/nerdit-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nerdit-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://nerdit.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nerdit-ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nerdit.ai/engine/quickstart
- group: auth
  href: https://artifacts.apis.io/nerdit-ai/security/nerdit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nerdit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nerdit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nerdit.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://nerdit.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://nerdit.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nerdit.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nerdit.ai/terms
created: '2026-11-19'
description: Nerdit provides a cloud platform for small software built with AI, enabling developers to quickly create, deploy, and share AI‑driven tools. Their mission is to make building and operating niche applications cheap and simple, offering both self‑hosted free options and a managed Pro service for teams. The platform emphasizes privacy, agent‑centric deployment, and seamless integration with popular AI models.
image: https://nerdit.ai/og-image.png
json_schemas:
- name: AccountDeletionView
  property_count: 11
  slug: nerdit-ai-account-deletion-view
- name: ConnectorView
  property_count: 7
  slug: nerdit-ai-connector-view
- name: DeviceLinkResponse
  property_count: 7
  slug: nerdit-ai-device-link-response
- name: GitHubDeployRequest
  property_count: 8
  slug: nerdit-ai-git-hub-deploy-request
- name: GitHubDeployView
  property_count: 14
  slug: nerdit-ai-git-hub-deploy-view
- name: NodeServiceView
  property_count: 15
  slug: nerdit-ai-node-service-view
jsonld:
- class_count: 120
  name: Nerdit Ai Context
  property_count: 265
  slug: nerdit-ai-context
layout: provider
modified: '2026-11-19'
name: Nerdit
nav: Providers
network: true
overview: 'Nerdit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Audit API, Auth API, and 10 more. Tagged areas include Company, Artificial Intelligence, Cloud, Platform, and Small Software.


  The Nerdit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nerdit''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Nerdit Plans Pricing
  plan_count: 2
  slug: nerdit-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Nerdit API Rules
  rule_count: 43
  severity_counts:
    error: 26
    hint: 0
    info: 2
    warn: 15
  slug: nerdit-ai-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 42.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.27
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Nerdit Authentication
  slug: nerdit-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nerdit Domain Security
  slug: nerdit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: nerdit-ai-billing-start-checkout
  slug: nerdit-ai-billing-start-checkout
  url: https://artifacts.apis.io/nerdit-ai/skills/nerdit-ai-billing-start-checkout.md
- name: nerdit-ai-create-and-retrieve-project
  slug: nerdit-ai-create-and-retrieve-project
  url: https://artifacts.apis.io/nerdit-ai/skills/nerdit-ai-create-and-retrieve-project.md
- name: nerdit-ai-invite-member
  slug: nerdit-ai-invite-member
  url: https://artifacts.apis.io/nerdit-ai/skills/nerdit-ai-invite-member.md
- name: nerdit-ai-login-flow
  slug: nerdit-ai-login-flow
  url: https://artifacts.apis.io/nerdit-ai/skills/nerdit-ai-login-flow.md
- name: nerdit-ai-oauth-authorization
  slug: nerdit-ai-oauth-authorization
  url: https://artifacts.apis.io/nerdit-ai/skills/nerdit-ai-oauth-authorization.md
slug: nerdit-ai
tags:
- Company
- Artificial Intelligence
- Cloud
- Platform
- Small Software
- Developer Tools
website: https://nerdit.ai/
---
