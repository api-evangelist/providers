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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Primary GraphQL API for companies, tests, test sessions, live interviews, and interview templates. Authenticated with an API key.
  name: CodeSignal GraphQL API
  slug: codesignal-graphql-api
- description: Outbound webhook events across assessment, candidate, auditor, and live-interview workflows. Deliveries are signed with HMAC-SHA256.
  name: CodeSignal Webhook API
  slug: codesignal-webhook-api
- baseURL: https://codesignal.com/learn
  baseurl_source: declared
  description: The Organization API from Codesignal — 5 operation(s) for organization.
  name: Codesignal Organization API
  phrasing_intents:
  - id: getApiV1OrganizationsMembers
    intent: List members of my organization
    question: Who are the members of my organization?
  - id: getApiV1OrganizationsMembersByMemberId
    intent: Get one organization member
    question: What are the details of a specific organization member?
  - id: getApiV1OrganizationsMembersSkillSets
    intent: List skill sets of organization members
    question: Which skill sets do my organization's members have?
  - id: getApiV1OrganizationsMembersProgress
    intent: List progress of organization members
    question: How far are my organization's members along in their learning?
  - id: getApiV1OrganizationsMembersByMemberIdProgress
    intent: Get progress for one member
    question: What is the learning progress of a specific member?
  phrasing_ops: 5
  slug: codesignal-organization-api
artifact_total: 18
asyncapis:
- description: ''
  name: Codesignal Webhooks
  slug: codesignal-webhooks
collections:
- collection_type: open
  name: Codesignal Learn Public Organization API
  slug: open-codesignal-organization-api
common:
- group: commercial
  href: https://artifacts.apis.io/codesignal/plans/codesignal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codesignal-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://codesignal.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://codesignal.com/feed/
- group: other
  href: https://artifacts.apis.io/codesignal/capabilities/codesignal-capability-edges.yml
  title: Codesignal Business Capability Map
  type: CapabilityMap
  url: capabilities/codesignal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codesignal/mcp/codesignal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/codesignal-mcp.yml
- group: design
  href: https://artifacts.apis.io/codesignal/asyncapi/codesignal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/codesignal-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/codesignal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/codesignal/authentication/codesignal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codesignal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/codesignal/scopes/codesignal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/codesignal-scopes.yml
- group: design
  href: https://artifacts.apis.io/codesignal/conventions/codesignal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/codesignal-conventions.yml
- group: design
  href: https://artifacts.apis.io/codesignal/errors/codesignal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codesignal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codesignal/data-model/codesignal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codesignal-data-model.yml
- group: design
  href: https://artifacts.apis.io/codesignal/conformance/codesignal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codesignal-conformance.yml
- group: design
  href: https://artifacts.apis.io/codesignal/lifecycle/codesignal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/codesignal-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codesignal.com/
- group: other
  href: https://artifacts.apis.io/codesignal/overlays/codesignal-learn-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/codesignal-learn-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/codesignal/llms/codesignal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codesignal-llms.txt
- group: agent
  href: https://artifacts.apis.io/codesignal/well-known/codesignal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codesignal-well-known.yml
- group: auth
  href: https://artifacts.apis.io/codesignal/well-known/codesignal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codesignal-security.txt
- group: auth
  href: https://artifacts.apis.io/codesignal/security/codesignal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/codesignal-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://codesignal.com/security/disclosure-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.codesignal.com/
- group: auth
  href: https://artifacts.apis.io/codesignal/security/codesignal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codesignal-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.codesignal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.codesignal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://codesignal.github.io/developer-docs/graphql/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/codesignal
- group: operate
  title: ''
  type: Support
  url: https://support.codesignal.com/
- group: company
  title: ''
  type: Blog
  url: https://codesignal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://codesignal.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.codesignal.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codesignal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codesignal.com/privacy
- group: company
  title: ''
  type: Website
  url: https://codesignal.com
- group: commercial
  href: https://artifacts.apis.io/codesignal/terms/codesignal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/codesignal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/codesignal/privacy/codesignal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/codesignal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/codesignal/compliance/codesignal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/codesignal-compliance.yml
- group: other
  href: https://artifacts.apis.io/codesignal/eligibility/codesignal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/codesignal-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/codesignal/data-license/codesignal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/codesignal-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/codesignal/learn_cosmo-chat
created: '2026-07-17'
description: CodeSignal is a technical interview and skills-assessment platform used by companies to screen, interview, and upskill software engineers. Its developer surface includes a GraphQL API (companies, tests, test sessions, interviews, and interview templates), a versioned Learn REST API (OpenAPI 3.1) for organization members, skill sets, and learning progress, a webhook event API covering assessment, candidate, auditor, and live-interview workflows with HMAC-SHA256 signed deliveries, and an official remote MCP server that lets AI agents work with assessments, candidate sessions, and interviews. CodeSignal is backed by Menlo Ventures.
finops:
- has_sources: true
  method: derived
  name: Codesignal Finops
  primary_unit: user
  service_category: ''
  slug: codesignal-finops
  template: false
image: https://codesignal.com/wp-content/uploads/2022/12/codesignal-fallbck.jpg
layout: provider
mcp_servers:
- description: Official remote MCP server that lets AI agents work with CodeSignal assessments, candidate test sessions, and live interviews.
  name: Codesignal MCP Server
  slug: codesignal
modified: '2026-10-06'
name: Codesignal
nav: Providers
network: true
overview: 'Codesignal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Organization API, and 2 more. Tagged areas include Company, Technical Interview, Skills Assessment, Hiring, and Recruiting.


  The Codesignal catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Codesignal''s developer surface includes engineering blog, authentication, documentation, API reference, support, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Codesignal Plans Pricing
  plan_count: 11
  slug: codesignal-plans-pricing
- name: Codesignal Price Estimates
  plan_count: 0
  slug: codesignal-price-estimates
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Codesignal API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: codesignal-rules
scopes:
- name: Codesignal Scopes
  scope_count: 1
  slug: codesignal-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 18.4
      score: 44.8
      weight: 0.15
    base: 53.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.0
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 53.4
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 57.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/codesignal/codesignal-2026-07-25T205933.png
security:
- kind: authentication
  name: Codesignal Authentication
  slug: codesignal-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Codesignal Domain Security
  slug: codesignal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Codesignal Vulnerability Disclosure
  slug: codesignal-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Codesignal Trust Center
  slug: codesignal-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Schedule and run a CodeSignal live interview
  slug: codesignal-run-live-interview
  url: https://artifacts.apis.io/codesignal/skills/codesignal-run-live-interview.md
- name: Screen a candidate with a CodeSignal assessment
  slug: codesignal-screen-candidate
  url: https://artifacts.apis.io/codesignal/skills/codesignal-screen-candidate.md
- name: Track organization learning progress via the Learn API
  slug: codesignal-track-learn-progress
  url: https://artifacts.apis.io/codesignal/skills/codesignal-track-learn-progress.md
slug: codesignal
tags:
- Company
- Technical Interview
- Skills Assessment
- Hiring
- Recruiting
- Developer Skills
- Assessment
- Education
- GraphQL
- Webhook
website: https://codesignal.com
---
