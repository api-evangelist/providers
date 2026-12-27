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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 115
  human_in_the_loop: 4
  name: Skillhook Cloud Agentic Access
  operation_count: 167
  slug: skillhook-dev-agentic-access
  summary_line: 167 operations · 115 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: The key and its organisation
  name: Skillhook Cloud Account API
  slug: skillhook-dev-account-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: The plans, and what the organisation uses of its plan
  name: Skillhook Cloud Billing API
  slug: skillhook-dev-billing-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: Webhooks the machines received
  name: Skillhook Cloud Deliveries API
  slug: skillhook-dev-deliveries-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: The public feedback board (feature requests, published issues, votes, comments) and reviews
  name: Skillhook Cloud Feedback API
  slug: skillhook-dev-feedback-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: What the agents did, and their questions
  name: Skillhook Cloud Jobs API
  slug: skillhook-dev-jobs-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: Paired machines and the commands they run
  name: Skillhook Cloud Machines API
  slug: skillhook-dev-machines-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: Skills on the machines, runs and secrets
  name: Skillhook Cloud Skills API
  slug: skillhook-dev-skills-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: Problem reports to the Skillhook team
  name: Skillhook Cloud Support API
  slug: skillhook-dev-support-api
- baseURL: https://skillhook.dev
  baseurl_source: declared
  description: 'The operation catalogue: everything the dashboard does, for agents'
  name: Skillhook Cloud Tools API
  slug: skillhook-dev-tools-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/skillhook-dev/agentic-access/skillhook-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skillhook-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/skillhook-dev/rate-limits/skillhook-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skillhook-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skillhook-dev/plans/skillhook-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skillhook-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/skillhook-dev/rules/skillhook-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/skillhook-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/skillhook-dev/json-ld/skillhook-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skillhook-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/skillhook-dev/vocabulary/skillhook-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skillhook-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skillhook-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skillhook-dev/data-model/skillhook-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skillhook-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/skillhook-dev/cli/skillhook-dev-cli.yml
  title: ''
  type: CLI
  url: cli/skillhook-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/skillhook-dev/changelog/skillhook-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/skillhook-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/skillhook-dev/conventions/skillhook-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/skillhook-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/skillhook-dev/conventions/skillhook-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skillhook-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skillhook-dev/scopes/skillhook-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skillhook-dev-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://skillhook.dev/api/health
- group: design
  href: https://artifacts.apis.io/skillhook-dev/lifecycle/skillhook-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skillhook-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skillhook-dev/errors/skillhook-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skillhook-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skillhook-dev/conformance/skillhook-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skillhook-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/skillhook-dev/overlays/skillhook-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skillhook-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/skillhook-dev/llms/skillhook-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skillhook-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/skillhook-dev/mcp/skillhook-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/skillhook-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skillhook-dev/mcp/skillhook-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skillhook-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skillhook-dev/well-known/skillhook-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skillhook-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/skillhook-dev/hosts/skillhook-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/skillhook-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/skillhook-dev/integrations/skillhook-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/skillhook-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skillhook-dev/vendors/skillhook-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/skillhook-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/skillhook-dev/packages/skillhook-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/skillhook-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/skillhook-dev/packages/skillhook-dev-packages.yml
  title: ''
  type: Packages
  url: packages/skillhook-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/skillhook-dev/authentication/skillhook-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skillhook-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skillhook-dev/security/skillhook-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skillhook-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skillhook.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://skillhook.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://skillhook.dev/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skillhook.dev/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://skillhook.dev/install
- group: operate
  title: ''
  type: ChangeLog
  url: https://skillhook.dev/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://skillhook.dev/pricing
- group: other
  title: ''
  type: Feedback
  url: https://skillhook.dev/feedback
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MeterApp
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/MeterApp/skillhook
- group: start
  title: ''
  type: SignUp
  url: https://skillhook.dev/login?next=%2F
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skillhook.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skillhook.dev/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://skillhook.dev/llms.txt
created: '2026-12-24'
description: Skillhook Cloud is the hosted control plane for skillhook machines, built by Meter (Meter App Inc.). The open-source skillhook tool (npm @meterapp/skillhook) turns a machine into a webhook endpoint that runs Agent Skills (SKILL.md files) with Claude Code, Codex or a shell command when a webhook, a schedule or an API call arrives, so errors, tickets and leads are handled as they come in and the agent stops to ask when a decision belongs to a person. The cloud lets people, programs and agents see and operate every machine in an organisation through a dashboard, a REST API authenticated with organisation API keys, a hosted MCP server and the skillhook CLI.
image: https://skillhook.dev/opengraph-image
jsonld:
- class_count: 1
  name: Skillhook Dev Context
  property_count: 8
  slug: skillhook-dev-context
layout: provider
mcp_servers:
- description: 'Skillhook Cloud serves its whole operation catalogue as an MCP server: Streamable HTTP, stateless, authenticated with an organisation API key (shc_...) as a bearer token, or by OAuth for chat connecto'
  name: Skillhook Cloud MCP server
  slug: skillhook-cloud-mcp-server
modified: '2026-12-24'
name: Skillhook Cloud
nav: Providers
network: true
overview: 'Skillhook Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Billing API, Deliveries API, and 6 more. Tagged areas include Company, AI Agents, Webhook, Agent Skills, and Claude Code.


  The Skillhook Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skillhook Cloud''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 36 more developer resources.'
plans:
- name: Skillhook Cloud Plans Pricing
  plan_count: 4
  slug: skillhook-dev-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 7
  name: Skillhook Cloud Rate Limits
  slug: skillhook-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Skillhook Cloud API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 8
  slug: skillhook-dev-rules
scopes:
- name: Skillhook Cloud Scopes
  scope_count: 3
  slug: skillhook-dev-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.04
  coverage:
    artifact_dirs: 28
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 71.1
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Skillhook Cloud Authentication
  slug: skillhook-dev-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Skillhook Cloud Domain Security
  slug: skillhook-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: build-a-first-automation
  slug: skillhook-dev-build-a-first-automation
  url: https://artifacts.apis.io/skillhook-dev/skills/skillhook-dev-build-a-first-automation.md
- name: replay-a-webhook-delivery
  slug: skillhook-dev-replay-a-webhook-delivery
  url: https://artifacts.apis.io/skillhook-dev/skills/skillhook-dev-replay-a-webhook-delivery.md
- name: report-an-issue
  slug: skillhook-dev-report-an-issue
  url: https://artifacts.apis.io/skillhook-dev/skills/skillhook-dev-report-an-issue.md
- name: run-a-skill-on-a-machine
  slug: skillhook-dev-run-a-skill-on-a-machine
  url: https://artifacts.apis.io/skillhook-dev/skills/skillhook-dev-run-a-skill-on-a-machine.md
- name: triage-the-organisation
  slug: skillhook-dev-triage-the-organisation
  url: https://artifacts.apis.io/skillhook-dev/skills/skillhook-dev-triage-the-organisation.md
slug: skillhook-dev
tags:
- Company
- AI Agents
- Webhook
- Agent Skills
- Claude Code
- Codex
- Automation
- MCP
website: https://skillhook.dev/
---
