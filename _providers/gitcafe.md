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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 293
  human_in_the_loop: 15
  name: GitCafe Agentic Access
  operation_count: 565
  slug: gitcafe-agentic-access
  summary_line: 565 operations · 293 acting · 15 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server operated by GitCafe at https://git.cafe/mcp, a separate OAuth protected resource from /api (protected-resource metadata at /.well-known/oauth-protected-resource/mcp per the OpenAPI d
  name: GitCafe MCP Server
  slug: gitcafe-mcp-server
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Actions API from GitCafe, for actions.
  name: GitCafe Actions API
  slug: gitcafe-actions-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Administration API from GitCafe, for administration.
  name: GitCafe Administration API
  slug: gitcafe-administration-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Apps API from GitCafe, for apps.
  name: GitCafe Apps API
  slug: gitcafe-apps-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Attachments API from GitCafe, for attachments.
  name: GitCafe Attachments API
  slug: gitcafe-attachments-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Authentication API from GitCafe, for authentication.
  name: GitCafe Authentication API
  slug: gitcafe-authentication-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Avatars API from GitCafe, for avatars.
  name: GitCafe Avatars API
  slug: gitcafe-avatars-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Billing API from GitCafe, for billing.
  name: GitCafe Billing API
  slug: gitcafe-billing-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The CI API from GitCafe, for ci.
  name: GitCafe CI API
  slug: gitcafe-ci-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Comments API from GitCafe, for comments.
  name: GitCafe Comments API
  slug: gitcafe-comments-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Credentials API from GitCafe, for credentials.
  name: GitCafe Credentials API
  slug: gitcafe-credentials-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Feedback API from GitCafe, for feedback.
  name: GitCafe Feedback API
  slug: gitcafe-feedback-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Git mirrors API from GitCafe, for git mirrors.
  name: GitCafe Git mirrors API
  slug: gitcafe-git-mirrors-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The GitHub API from GitCafe, for github.
  name: GitCafe GitHub API
  slug: gitcafe-github-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Issues API from GitCafe, for issues.
  name: GitCafe Issues API
  slug: gitcafe-issues-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The OAuth API from GitCafe, for oauth.
  name: GitCafe OAuth API
  slug: gitcafe-oauth-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Organizations API from GitCafe, for organizations.
  name: GitCafe Organizations API
  slug: gitcafe-organizations-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Pull Requests API from GitCafe, for pull requests.
  name: GitCafe Pull Requests API
  slug: gitcafe-pull-requests-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Repositories API from GitCafe, for repositories.
  name: GitCafe Repositories API
  slug: gitcafe-repositories-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Repository emojis API from GitCafe, for repository emojis.
  name: GitCafe Repository emojis API
  slug: gitcafe-repository-emojis-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Repository source API from GitCafe, for repository source.
  name: GitCafe Repository source API
  slug: gitcafe-repository-source-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Teams API from GitCafe, for teams.
  name: GitCafe Teams API
  slug: gitcafe-teams-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Users API from GitCafe, for users.
  name: GitCafe Users API
  slug: gitcafe-users-api
- baseURL: https://git.cafe/api
  baseurl_source: declared
  description: The Webhooks API from GitCafe, for webhooks.
  name: GitCafe Webhooks API
  slug: gitcafe-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Gitcafe Webhooks
  slug: gitcafe-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/gitcafe/agentic-access/gitcafe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitcafe-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gitcafe/rate-limits/gitcafe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitcafe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitcafe/plans/gitcafe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitcafe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/rules/gitcafe-rules.yml
  title: ''
  type: Spectral
  url: rules/gitcafe-rules.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/json-ld/gitcafe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gitcafe-context.jsonld
- group: design
  href: https://artifacts.apis.io/gitcafe/vocabulary/gitcafe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitcafe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gitcafe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/asyncapi/gitcafe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/gitcafe-webhooks.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/data-model/gitcafe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gitcafe-data-model.yml
- group: build
  href: https://artifacts.apis.io/gitcafe/cli/gitcafe-cli.yml
  title: ''
  type: CLI
  url: cli/gitcafe-cli.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/conventions/gitcafe-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gitcafe-conventions.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/conventions/gitcafe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gitcafe-conventions.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/lifecycle/gitcafe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gitcafe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/errors/gitcafe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitcafe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitcafe/conformance/gitcafe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitcafe-conformance.yml
- group: other
  href: https://artifacts.apis.io/gitcafe/overlays/gitcafe-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gitcafe-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gitcafe/llms/gitcafe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitcafe-llms.txt
- group: build
  href: https://artifacts.apis.io/gitcafe/mcp/gitcafe-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gitcafe-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gitcafe/mcp/gitcafe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitcafe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gitcafe/well-known/gitcafe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitcafe-well-known.yml
- group: other
  href: https://artifacts.apis.io/gitcafe/hosts/gitcafe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitcafe-hosts.yml
- group: build
  href: https://artifacts.apis.io/gitcafe/integrations/gitcafe-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gitcafe-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/gitcafe/packages/gitcafe-packages.yml
  title: ''
  type: SDKs
  url: packages/gitcafe-packages.yml
- group: build
  href: https://artifacts.apis.io/gitcafe/packages/gitcafe-packages.yml
  title: ''
  type: Packages
  url: packages/gitcafe-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://git.cafe/docs/repositories/releases
- group: auth
  href: https://artifacts.apis.io/gitcafe/scopes/gitcafe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitcafe-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gitcafe/authentication/gitcafe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitcafe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gitcafe/security/gitcafe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitcafe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://git.cafe
- group: docs
  title: ''
  type: Documentation
  url: https://git.cafe/docs
- group: docs
  title: ''
  type: APIReference
  url: https://git.cafe/docs/reference/api
- group: start
  title: ''
  type: GettingStarted
  url: https://git.cafe/docs/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://git.cafe/pricing
- group: start
  title: ''
  type: SignUp
  url: https://git.cafe/auth/sign-up
- group: start
  title: ''
  type: Login
  url: https://git.cafe/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://git.cafe/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://git.cafe/legal/privacy
created: '2026-12-16'
description: GitCafe (git.cafe) is a Y Combinator-backed Git hosting and code review platform offering repositories, issues, pull requests and stacked pull requests, usable on its own or kept in one-way or two-way sync with GitHub. Developers work in the browser, through the Cafe CLI (@gitcafe/cli), a public REST API with a published OpenAPI description, webhooks, GitHub Actions-compatible CI, and a remote MCP server at git.cafe/mcp with installable coding-agent skills.
image: https://git.cafe/assets/social-937076bca1010630.png
json_schemas:
- name: CommentRead
  property_count: 21
  slug: gitcafe-comment-read
- name: IssueDetail
  property_count: 32
  slug: gitcafe-issue-detail
- name: IssuePage
  property_count: 3
  slug: gitcafe-issue-page
- name: PullRead
  property_count: 44
  slug: gitcafe-pull-read
- name: RulesetRule
  property_count: 0
  slug: gitcafe-ruleset-rule
- name: ScopeStatement
  property_count: 0
  slug: gitcafe-scope-statement
jsonld:
- class_count: 120
  name: Gitcafe Context
  property_count: 351
  slug: gitcafe-context
layout: provider
mcp_servers:
- description: Remote MCP server at git.cafe requiring OAuth; 23 tools listed.
  name: GitCafe MCP Server
  slug: gitcafe-mcp-server
modified: '2026-12-16'
name: GitCafe
nav: Providers
network: true
overview: 'GitCafe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Actions API, Administration API, Apps API, and 21 more. Tagged areas include Company, Git Hosting, Code Review, Pull Requests, and Developer Tools.


  The GitCafe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GitCafe''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 30 more developer resources.'
plans:
- name: GitCafe Plans Pricing
  plan_count: 5
  slug: gitcafe-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 12
  name: GitCafe Rate Limits
  slug: gitcafe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: GitCafe API Rules
  rule_count: 56
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 15
  slug: gitcafe-rules
scopes:
- name: GitCafe Scopes
  scope_count: 95
  slug: gitcafe-scopes
  summary_line: 95 scopes · authorizationCode
score:
  band: exemplar
  composite: 74.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 62.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.99
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.6
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 76.7
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 100.0
security:
- kind: authentication
  name: GitCafe Authentication
  slug: gitcafe-authentication
  summary_line: apiKey/http/oauth2 · 8 schemes
- kind: domain-security
  name: GitCafe Domain Security
  slug: gitcafe-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: gitcafe-explore-repository
  slug: gitcafe-explore-repository
  url: https://artifacts.apis.io/gitcafe/skills/gitcafe-explore-repository.md
- name: gitcafe-review-and-merge-pull-request
  slug: gitcafe-review-and-merge-pull-request
  url: https://artifacts.apis.io/gitcafe/skills/gitcafe-review-and-merge-pull-request.md
- name: gitcafe-triage-issue
  slug: gitcafe-triage-issue
  url: https://artifacts.apis.io/gitcafe/skills/gitcafe-triage-issue.md
slug: gitcafe
tags:
- Company
- Git Hosting
- Code Review
- Pull Requests
- Developer Tools
- Version Control
- CLI
- MCP
website: https://git.cafe
---
