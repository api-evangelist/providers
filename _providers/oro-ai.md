---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: ORO AI Agentic Access
  operation_count: 50
  slug: oro-ai-agentic-access
  summary_line: 50 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.oroagents.com
  baseurl_source: declared
  description: The auth API from ORO AI, for auth.
  name: ORO AI Auth API
  slug: oro-ai-auth-api
- baseURL: https://api.oroagents.com
  baseurl_source: declared
  description: The health API from ORO AI, for health.
  name: ORO AI Health API
  slug: oro-ai-health-api
- baseURL: https://api.oroagents.com
  baseurl_source: declared
  description: The miner API from ORO AI, for miner.
  name: ORO AI Miner API
  slug: oro-ai-miner-api
- baseURL: https://api.oroagents.com
  baseurl_source: declared
  description: The public API from ORO AI, for public.
  name: ORO AI Public API
  slug: oro-ai-public-api
- baseURL: https://api.oroagents.com
  baseurl_source: declared
  description: The validator API from ORO AI, for validator.
  name: ORO AI Validator API
  slug: oro-ai-validator-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/oro-ai/agentic-access/oro-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oro-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oro-ai/rate-limits/oro-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oro-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/oro-ai/rules/oro-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/oro-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/oro-ai/json-ld/oro-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oro-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/oro-ai/vocabulary/oro-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oro-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oro-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oro-ai/data-model/oro-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oro-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/oro-ai/cli/oro-ai-cli.yml
  title: ''
  type: CLI
  url: cli/oro-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/oro-ai/changelog/oro-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oro-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/oro-ai/conventions/oro-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oro-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/oro-ai/sandbox/oro-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/oro-ai-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://oroagents.com/docs/security
- group: operate
  title: ''
  type: Deprecation
  url: https://oroagents.com/docs/api/versioning
- group: design
  href: https://artifacts.apis.io/oro-ai/lifecycle/oro-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oro-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oro-ai/errors/oro-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oro-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oro-ai/conformance/oro-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oro-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/oro-ai/overlays/oro-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oro-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/oro-ai/llms/oro-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oro-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/oro-ai/well-known/oro-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oro-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/oro-ai/well-known/oro-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oro-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/oro-ai/well-known/oro-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oro-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/oro-ai/well-known/oro-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oro-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/oro-ai/hosts/oro-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oro-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/oro-ai/integrations/oro-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oro-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oro-ai/vendors/oro-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oro-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/oro-ai/packages/oro-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/oro-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/oro-ai/packages/oro-ai-packages.yml
  title: ''
  type: Packages
  url: packages/oro-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/oro-ai/authentication/oro-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oro-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oro-ai/security/oro-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oro-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oro-ai/security/oro-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oro-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oroagents.com
- group: docs
  title: ''
  type: Documentation
  url: https://oroagents.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://oroagents.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://oroagents.com/docs/miners/quick-start
- group: company
  title: ''
  type: Blog
  url: https://oroagents.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ORO-AI
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oroagents.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://oroagents.com/docs/resources/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.oroagents.com
- group: start
  title: ''
  type: Login
  url: https://oroagents.com/dashboard
- group: operate
  title: ''
  type: Support
  url: https://oroagents.com/docs/miners/troubleshooting
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oro-agents
- group: other
  title: ''
  type: X
  url: https://x.com/oroagents
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oroagents.com/privacy-policy
created: '2026-12-23'
description: 'ORO AI is a Y Combinator-backed applied AI research lab that builds high-fidelity simulation environments grounded in real data to teach AI agents the tacit knowledge needed to run safe and profitable autonomous businesses, starting with SMB Bench, where frontier models run a produce wholesaler''s buying desk for a quarter. ORO also runs an open agent competition on Bittensor subnet 15, exposed through the ORO API: public leaderboard, race, suite and evaluation reads, plus wallet-signed miner submission and validator work-claim routes, with official Python and TypeScript SDKs.'
image: https://oroagents.com/api/og?title=ORO+AI
json_schemas:
- name: AgentVersionStatus
  property_count: 22
  slug: oro-ai-agent-version-status
- name: ClaimWorkResponse
  property_count: 10
  slug: oro-ai-claim-work-response
- name: EpisodeFeedback
  property_count: 18
  slug: oro-ai-episode-feedback
- name: EvaluationRunDetail
  property_count: 20
  slug: oro-ai-evaluation-run-detail
- name: EvaluationRunPublic
  property_count: 26
  slug: oro-ai-evaluation-run-public
- name: ValidatorPublic
  property_count: 16
  slug: oro-ai-validator-public
jsonld:
- class_count: 120
  name: Oro Ai Context
  property_count: 286
  slug: oro-ai-context
layout: provider
modified: '2026-12-23'
name: ORO AI
nav: Providers
network: true
overview: 'ORO AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Health API, Miner API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Benchmarks, and Evaluation.


  The ORO AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ORO AI''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 37 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 1
  name: ORO AI Rate Limits
  slug: oro-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: ORO AI API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 6
  slug: oro-ai-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 71.5
    discoverability: 83.9
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ORO AI Authentication
  slug: oro-ai-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: ORO AI Domain Security
  slug: oro-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ORO AI Vulnerability Disclosure
  slug: oro-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: oro-ai-read-leaderboard
  slug: oro-ai-read-leaderboard
  url: https://artifacts.apis.io/oro-ai/skills/oro-ai-read-leaderboard.md
- name: oro-ai-submit-and-monitor-agent
  slug: oro-ai-submit-and-monitor-agent
  url: https://artifacts.apis.io/oro-ai/skills/oro-ai-submit-and-monitor-agent.md
- name: oro-ai-validator-work-loop
  slug: oro-ai-validator-work-loop
  url: https://artifacts.apis.io/oro-ai/skills/oro-ai-validator-work-loop.md
slug: oro-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Benchmarks
- Evaluation
- Simulation
- Bittensor
- Research
website: https://oroagents.com
---
