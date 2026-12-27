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
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Graphite Agentic Access
  operation_count: 7
  slug: graphite-com-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://app.graphite.dev
  baseurl_source: declared
  description: Graphite CLI authentication with a Graphite auth token.
  name: Graphite Authentication API
  phrasing_intents:
  - id: authenticateCli
    intent: Authenticate the gt CLI
    question: How do I log in to the gt CLI so I can open pull requests?
  phrasing_ops: 1
  slug: graphite-com-authentication-api
- baseURL: https://app.graphite.dev
  baseurl_source: declared
  description: GitHub App install and webhook integration entry points.
  name: Graphite GitHub App API
  phrasing_intents:
  - id: installGitHubApp
    intent: Install the Graphite GitHub App
    question: How do I install the Graphite GitHub App on my organization?
  - id: getMarketplaceListing
    intent: View the Graphite GitHub Marketplace listing
    question: Where is the Graphite app listed on the GitHub Marketplace?
  phrasing_ops: 2
  slug: graphite-com-github-app-api
- baseURL: https://app.graphite.dev
  baseurl_source: declared
  description: Graphite merge queue actions.
  name: Graphite Merge Queue API
  phrasing_intents:
  - id: mergeStack
    intent: Merge a stack of pull requests
    question: How do I merge a stack of pull requests through the merge queue?
  phrasing_ops: 1
  slug: graphite-com-merge-queue-api
- baseURL: https://app.graphite.dev
  baseurl_source: declared
  description: Create, submit, sync, and merge stacked pull requests via the gt CLI.
  name: Graphite Stacks API
  phrasing_intents:
  - id: createBranch
    intent: Create a stacked branch
    question: How do I create a new branch stacked on the current one?
  - id: submitStack
    intent: Submit stacked branches to GitHub
    question: How do I push my stacked branches to GitHub and open pull requests?
  - id: syncStack
    intent: Sync stacked branches with remote
    question: How do I pull remote changes and restack my branches?
  phrasing_ops: 3
  slug: graphite-com-stacks-api
artifact_total: 31
collections:
- collection_type: open
  name: Graphite Platform Authentication API
  slug: open-graphite-com-authentication-api
- collection_type: open
  name: Graphite Platform Authentication GitHub App API
  slug: open-graphite-com-github-app-api
- collection_type: open
  name: Graphite Platform Authentication Merge Queue API
  slug: open-graphite-com-merge-queue-api
- collection_type: open
  name: Graphite Platform Authentication Stacks API
  slug: open-graphite-com-stacks-api
- collection_type: open
  name: Graphite Platform
  slug: open-graphite-com
common:
- group: design
  href: https://artifacts.apis.io/graphite-com/rules/graphite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/graphite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/graphite-com/json-ld/graphite-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/graphite-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/graphite-com/vocabulary/graphite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/graphite-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/graphite-com/data-model/graphite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/graphite-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cursor.com
- group: operate
  href: https://artifacts.apis.io/graphite-com/lifecycle/graphite-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/graphite-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/graphite-com/errors/graphite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/graphite-com-problem-types.yml
- group: other
  href: https://artifacts.apis.io/graphite-com/overlays/graphite-com-authentication-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/graphite-com-authentication-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/graphite-com/a2a/graphite-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/graphite-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/graphite-com/hosts/graphite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graphite-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/graphite-com/integrations/graphite-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/graphite-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/graphite-com/vendors/graphite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graphite-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/graphite-com/packages/graphite-com-packages.yml
  title: ''
  type: SDKs
  url: packages/graphite-com-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.mintlify.dev/llms.txt
- group: other
  href: https://artifacts.apis.io/graphite-com/capabilities/graphite-com-capability-edges.yml
  title: Graphite Business Capability Map
  type: CapabilityMap
  url: capabilities/graphite-com-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/withgraphite/agent-skills/issues
- group: agent
  href: https://artifacts.apis.io/graphite-com/agentic-access/graphite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/graphite-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/graphite-com/security/graphite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphite-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/graphite-com/authentication/graphite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/graphite-com-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withgraphite
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/graphite-dev
- group: company
  title: ''
  type: Website
  url: https://graphite.com
- group: docs
  title: ''
  type: Documentation
  url: https://graphite.com/docs
- group: commercial
  href: https://artifacts.apis.io/graphite-com/plans/graphite-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graphite-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/graphite-com/rate-limits/graphite-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/graphite-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/graphite-com/finops/graphite-com-finops.yml
  title: ''
  type: FinOps
  url: finops/graphite-com-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://graphite.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://graphite.com/docs/get-started
- group: docs
  title: ''
  type: Guides
  url: https://graphite.com/guides
- group: build
  href: https://artifacts.apis.io/graphite-com/cli/graphite-com-cli.yml
  title: Graphite CLI (gt) command surface
  type: CLI
  url: cli/graphite-com-cli.yml
- group: docs
  title: ''
  type: CLIDocumentation
  url: https://graphite.com/docs/command-reference
- group: agent
  href: https://artifacts.apis.io/graphite-com/mcp/graphite-com-mcp.yml
  title: GT MCP server
  type: MCPServer
  url: mcp/graphite-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/graphite-com/skills/_index.yml
  title: Graphite agent skills
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/graphite-com/packages/graphite-com-packages.yml
  title: ''
  type: Packages
  url: packages/graphite-com-packages.yml
- group: design
  href: https://artifacts.apis.io/graphite-com/conventions/graphite-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/graphite-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/graphite-com/conventions/graphite-com-conventions.yml
  title: Idempotent gt submit / sync / restack semantics
  type: Idempotency
  url: conventions/graphite-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/graphite-com/lifecycle/graphite-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/graphite-com-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.graphite.com
- group: operate
  href: https://artifacts.apis.io/graphite-com/changelog/graphite-com-changelog.yml
  title: Graphite CLI changelog
  type: ChangeLog
  url: changelog/graphite-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/graphite-com/conformance/graphite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/graphite-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/graphite-com/security/graphite-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/graphite-com-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://graphite.com/docs/privacy-and-security
- group: auth
  href: https://artifacts.apis.io/graphite-com/security/graphite-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/graphite-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://graphite.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://graphite.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.graphite.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.graphite.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graphite.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graphite.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@graphite.com
- group: operate
  title: ''
  type: Community
  url: https://community.graphite.com
- group: build
  title: Graphite agent skills repository
  type: SourceCode
  url: https://github.com/withgraphite/agent-skills
- group: other
  title: ''
  type: Customers
  url: https://graphite.com/customers
- group: other
  title: ''
  type: Features
  url: https://graphite.com/features
- group: company
  title: ''
  type: Careers
  url: https://graphite.com/careers
- group: company
  title: ''
  type: Twitter
  url: https://x.com/graphite
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@withgraphite
- group: commercial
  href: https://artifacts.apis.io/graphite-com/terms/graphite-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/graphite-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/graphite-com/privacy/graphite-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/graphite-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/graphite-com/eligibility/graphite-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/graphite-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/graphite-com/ai-preferences/graphite-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/graphite-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/graphite-com/data-license/graphite-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/graphite-com-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: Graphite's developer docs are a Mintlify SPA; the HTML shell returns no spec and only markdown is available via Accept header, preventing automated contract discovery.
  evidence:
  - status: 308
    url: https://graphite.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-20'
description: Graphite is a code review platform built on top of GitHub for stacking pull requests, AI code review, and merging at scale. The gt CLI creates and submits stacked PRs, Graphite Agent (Diamond) provides codebase-aware AI review and chat, and a merge queue batches and tests PRs in parallel. Graphite has no standalone public REST API - it integrates through a GitHub App that consumes GitHub webhooks, the gt CLI (authenticated with a Graphite token), the GT MCP server, and label / GitHub-mediated integrations (Slack, Linear, external merge queue).
finops:
- has_sources: true
  method: derived
  name: Graphite Finops
  primary_unit: user/month, billed annually
  service_category: ''
  slug: graphite-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/graphite-com.png
json_schemas:
- name: AuthRequest
  property_count: 1
  slug: graphite-com-auth-request
- name: AuthResult
  property_count: 2
  slug: graphite-com-auth-result
- name: Branch
  property_count: 3
  slug: graphite-com-branch
- name: CreateBranchRequest
  property_count: 3
  slug: graphite-com-create-branch-request
- name: MergeRequest
  property_count: 1
  slug: graphite-com-merge-request
- name: MergeResult
  property_count: 2
  slug: graphite-com-merge-result
- name: PullRequest
  property_count: 5
  slug: graphite-com-pull-request
- name: SubmitRequest
  property_count: 3
  slug: graphite-com-submit-request
- name: SyncResult
  property_count: 2
  slug: graphite-com-sync-result
jsonld:
- class_count: 9
  name: Graphite Com Context
  property_count: 21
  slug: graphite-com-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: GT MCP server
  slug: graphite
modified: '2026-08-04'
name: Graphite
nav: Providers
network: true
overview: 'Graphite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, GitHub App API, Merge Queue API, and 1 more. Tagged areas include Code Review, Stacked PRs, Merge Queue, AI Code Review, and Developer Tools.


  The Graphite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Graphite''s developer surface includes API reference, authentication, documentation, getting-started guide, CLI, changelog, engineering blog, and 55 more developer resources.'
plans:
- name: Graphite Plans Pricing
  plan_count: 4
  slug: graphite-com-plans-pricing
- name: Graphite Price Estimates
  plan_count: 0
  slug: graphite-com-price-estimates
random_paper: 16
rate_limits:
- limit_count: 4
  name: Graphite Rate Limits
  slug: graphite-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Graphite API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: graphite-com-rules
score:
  band: exemplar
  composite: 70.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.94
  coverage:
    artifact_dirs: 48
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 68.0
    developer_ergonomics: 79.1
    discoverability: 71.7
    operational_transparency: 54.8
  previous_composite: 70.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/graphite-com/graphite-com-2026-06-20T182329.png
security:
- kind: authentication
  name: Graphite Authentication
  slug: graphite-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Graphite Domain Security
  slug: graphite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Graphite Vulnerability Disclosure
  slug: graphite-com-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Graphite Trust Center
  slug: graphite-com-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: graphite
  slug: graphite-com-stacked-pull-requests
  url: https://artifacts.apis.io/graphite-com/skills/graphite-com-stacked-pull-requests.md
slug: graphite-com
tags:
- Code Review
- Stacked PRs
- Merge Queue
- AI Code Review
- Developer Tools
- GitHub
website: https://graphite.com
---
