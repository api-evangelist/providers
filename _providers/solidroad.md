---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Solidroad Agentic Access
  operation_count: 24
  slug: solidroad-agentic-access
  summary_line: 24 operations
api_count: 2
apis:
- description: A remote Model Context Protocol server advertised by Solidroad's own OAuth protected-resource metadata at https://api.solidroad.com/.well-known/oauth-protected-resource. It requires sign-in with a Sol
  name: Solidroad MCP Server
  slug: solidroad-mcp
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The assignments API from Solidroad, for assignments.
  name: Solidroad Assignments API
  slug: solidroad-assignments-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The attempts API from Solidroad, for attempts.
  name: Solidroad Attempts API
  slug: solidroad-attempts-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The deletions API from Solidroad, for deletions.
  name: Solidroad Deletions API
  slug: solidroad-deletions-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The enrollments API from Solidroad, for enrollments.
  name: Solidroad Enrollments API
  slug: solidroad-enrollments-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The groups API from Solidroad, for groups.
  name: Solidroad Groups API
  slug: solidroad-groups-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The people API from Solidroad, for people.
  name: Solidroad People API
  slug: solidroad-people-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The scorecards API from Solidroad, for scorecards.
  name: Solidroad Scorecards API
  slug: solidroad-scorecards-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: Role-play simulation data and transcripts
  name: Solidroad Simulations API
  slug: solidroad-simulations-api
- baseURL: https://api.solidroad.com
  baseurl_source: declared
  description: The whoami API from Solidroad, for whoami.
  name: Solidroad Whoami API
  slug: solidroad-whoami-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/solidroad/agentic-access/solidroad-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solidroad-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/solidroad/rate-limits/solidroad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solidroad-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/solidroad/rules/solidroad-rules.yml
  title: ''
  type: Spectral
  url: rules/solidroad-rules.yml
- group: design
  href: https://artifacts.apis.io/solidroad/json-ld/solidroad-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/solidroad-context.jsonld
- group: design
  href: https://artifacts.apis.io/solidroad/vocabulary/solidroad-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/solidroad-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/solidroad/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/solidroad/data-model/solidroad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solidroad-data-model.yml
- group: operate
  href: https://artifacts.apis.io/solidroad/changelog/solidroad-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solidroad-changelog.yml
- group: design
  href: https://artifacts.apis.io/solidroad/conventions/solidroad-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solidroad-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.solidroad.com/
- group: auth
  href: https://artifacts.apis.io/solidroad/security/solidroad-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solidroad-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/solidroad/security/solidroad-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/solidroad-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/solidroad/scopes/solidroad-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/solidroad-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.solidroad.com/api-reference/v2/introduction
- group: design
  href: https://artifacts.apis.io/solidroad/lifecycle/solidroad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solidroad-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/solidroad/errors/solidroad-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/solidroad-problem-types.yml
- group: design
  href: https://artifacts.apis.io/solidroad/conformance/solidroad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solidroad-conformance.yml
- group: agent
  href: https://artifacts.apis.io/solidroad/llms/solidroad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solidroad-llms.txt
- group: other
  href: https://artifacts.apis.io/solidroad/a2a/solidroad-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/solidroad-a2a.yml
- group: agent
  href: https://artifacts.apis.io/solidroad/well-known/solidroad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solidroad-well-known.yml
- group: other
  href: https://artifacts.apis.io/solidroad/hosts/solidroad-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solidroad-hosts.yml
- group: build
  href: https://artifacts.apis.io/solidroad/integrations/solidroad-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/solidroad-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/solidroad/vendors/solidroad-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solidroad-vendors.yml
- group: auth
  href: https://artifacts.apis.io/solidroad/authentication/solidroad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solidroad-authentication.yml
- group: auth
  href: https://artifacts.apis.io/solidroad/security/solidroad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solidroad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.solidroad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solidroad.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.solidroad.com/api-reference/v2/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.solidroad.com/api-reference/v2/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.solidroad.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.solidroad.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.solidroad.com/product-updates
- group: start
  title: ''
  type: Login
  url: https://app.solidroad.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.solidroad.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solidroad.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solidroad.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.solidroad.com/products/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.solidroad.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.solidroad.com/integrations
- group: company
  title: ''
  type: Partners
  url: https://www.solidroad.com/partners
- group: company
  title: ''
  type: Blog
  url: https://www.solidroad.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solidroad
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solidroad/
- group: other
  title: ''
  type: X
  url: https://x.com/getsolidroad
- group: other
  title: ''
  type: Subprocessors
  url: https://security.solidroad.com/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://security.solidroad.com/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.solidroad.com/legal/privacy-policy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.solidroad.com/legal/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/solidroad
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.solidroad.com/llms.txt
created: '2026-12-23'
description: Solidroad is an AI training platform for customer experience (CX) and support teams, backed by Y Combinator. Learners practice realistic AI customer simulations across chat, email, phone and video, and system simulations that replicate the tools a team uses, then receive instant feedback and coaching scored against custom scorecards. Trainers package simulations into assignments with passing scores and certification, and the same simulations run as hiring assessments. A read-only REST API (version 2) exports training data - assignments, enrollments, attempts and transcripts, simulations, scorecards, people and groups - for syncing into a customer's own systems, and an OAuth-protected remote MCP server is advertised on the API host.
image: https://www.solidroad.com/images/global/og-default.png
json_schemas:
- name: Attempt
  property_count: 26
  slug: solidroad-attempt
- name: AttemptTranscript
  property_count: 3
  slug: solidroad-attempt-transcript
- name: DeletionLastPage
  property_count: 2
  slug: solidroad-deletion-last-page
- name: DeletionPage
  property_count: 3
  slug: solidroad-deletion-page
- name: PaginatedResponse
  property_count: 3
  slug: solidroad-paginated-response
- name: ScorecardVersion
  property_count: 8
  slug: solidroad-scorecard-version
- name: Simulation
  property_count: 15
  slug: solidroad-simulation
jsonld:
- class_count: 45
  name: Solidroad Context
  property_count: 109
  slug: solidroad-context
layout: provider
mcp_servers:
- description: ''
  name: Solidroad MCP Server
  slug: mcp
modified: '2026-12-23'
name: Solidroad
nav: Providers
network: true
overview: 'Solidroad publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Assignments API, Attempts API, Deletions API, and 7 more. Tagged areas include Company, Artificial Intelligence, Customer Experience, Customer Service, and Training.


  The Solidroad catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Solidroad''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, signup flow, and 43 more developer resources.'
plans:
- name: Solidroad Plans Pricing
  plan_count: 0
  slug: solidroad-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: Solidroad Rate Limits
  slug: solidroad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Solidroad API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 5
  slug: solidroad-rules
scopes:
- name: Solidroad Scopes
  scope_count: 10
  slug: solidroad-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.91
      facet: regulatory
      mean: 15.1
      score: 54.5
      weight: 0.15
    base: 56.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 71.4
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 54.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Solidroad Authentication
  slug: solidroad-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Solidroad Domain Security
  slug: solidroad-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Solidroad Vulnerability Disclosure
  slug: solidroad-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Solidroad Trust Center
  slug: solidroad-trust-center
  summary_line: ISO 27001:2022, SOC 2
skill_count: 2
skills:
- name: incremental-training-sync
  slug: solidroad-incremental-training-sync
  url: https://artifacts.apis.io/solidroad/skills/solidroad-incremental-training-sync.md
- name: review-an-attempt
  slug: solidroad-review-an-attempt
  url: https://artifacts.apis.io/solidroad/skills/solidroad-review-an-attempt.md
slug: solidroad
tags:
- Company
- Artificial Intelligence
- Customer Experience
- Customer Service
- Training
- Learning and Development
- Simulation
- Coaching
website: https://www.solidroad.com/
---
