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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 1
  name: Fluid Agentic Access
  operation_count: 26
  slug: fluid-sh-agentic-access
  summary_line: 26 operations · 11 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fluid.sh
  baseurl_source: declared
  description: What a job could run on, asked before it is started.
  name: Fluid Before a job API
  slug: fluid-sh-before-a-job-api
- baseURL: https://api.fluid.sh
  baseurl_source: declared
  description: Who the key is, and its workspace.
  name: Fluid Identity API
  slug: fluid-sh-identity-api
- baseURL: https://api.fluid.sh
  baseurl_source: declared
  description: 'Jobs: starting them from an uploaded archive, reading them, and changing what runs.'
  name: Fluid Jobs API
  slug: fluid-sh-jobs-api
- baseURL: https://api.fluid.sh
  baseurl_source: declared
  description: 'What the workspace spent. Money is kept apart by kind of job: the balance and the compute usage are Fluid compute''s, and the usage report is own cloud''s. Neither counts the other.'
  name: Fluid Money API
  slug: fluid-sh-money-api
- baseURL: https://api.fluid.sh
  baseurl_source: declared
  description: What anyone may read. No key is needed.
  name: Fluid Open routes API
  slug: fluid-sh-open-routes-api
- baseURL: https://api.fluid.sh
  baseurl_source: declared
  description: Named values a job receives as environment variables when its spec lists the name in `secrets`. No route returns a value.
  name: Fluid Secrets API
  slug: fluid-sh-secrets-api
- baseURL: https://api.fluid.sh
  baseurl_source: declared
  description: Events Fluid sends to a workspace's own endpoints. An endpoint is set up in the console, by a person.
  name: Fluid Webhooks API
  slug: fluid-sh-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Fluid Sh Webhooks
  slug: fluid-sh-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fluid-sh/agentic-access/fluid-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fluid-sh-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fluid-sh/rate-limits/fluid-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluid-sh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluid-sh/plans/fluid-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluid-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/rules/fluid-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/fluid-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/json-ld/fluid-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fluid-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/fluid-sh/vocabulary/fluid-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fluid-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/asyncapi/fluid-sh-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fluid-sh-webhooks.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/data-model/fluid-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fluid-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/fluid-sh/cli/fluid-sh-cli.yml
  title: ''
  type: CLI
  url: cli/fluid-sh-cli.yml
- group: operate
  href: https://artifacts.apis.io/fluid-sh/changelog/fluid-sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fluid-sh-changelog.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/conventions/fluid-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fluid-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/conventions/fluid-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fluid-sh-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fluid.sh/security
- group: design
  href: https://artifacts.apis.io/fluid-sh/lifecycle/fluid-sh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fluid-sh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/errors/fluid-sh-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluid-sh-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/errors/fluid-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fluid-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fluid-sh/conformance/fluid-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluid-sh-conformance.yml
- group: other
  href: https://artifacts.apis.io/fluid-sh/overlays/fluid-sh-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fluid-sh-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fluid-sh/llms/fluid-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluid-sh-llms.txt
- group: build
  href: https://artifacts.apis.io/fluid-sh/mcp/fluid-sh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fluid-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fluid-sh/mcp/fluid-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fluid-sh-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fluid-sh/well-known/fluid-sh-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fluid-sh-www-security.txt
- group: auth
  href: https://artifacts.apis.io/fluid-sh/well-known/fluid-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fluid-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/fluid-sh/well-known/fluid-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluid-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluid-sh/hosts/fluid-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluid-sh-hosts.yml
- group: build
  href: https://artifacts.apis.io/fluid-sh/integrations/fluid-sh-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fluid-sh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fluid-sh/vendors/fluid-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluid-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/fluid-sh/packages/fluid-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/fluid-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/fluid-sh/packages/fluid-sh-packages.yml
  title: ''
  type: Packages
  url: packages/fluid-sh-packages.yml
- group: auth
  href: https://artifacts.apis.io/fluid-sh/authentication/fluid-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluid-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fluid-sh/security/fluid-sh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fluid-sh-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fluid-sh/security/fluid-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fluid-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fluid-sh/security/fluid-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluid-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluid.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://fluid.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fluid.sh/docs/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://fluid.sh/docs/reference/limits
- group: commercial
  title: ''
  type: Pricing
  url: https://fluid.sh/pricing
- group: start
  title: ''
  type: Login
  url: https://fluid.sh/app#/signin
- group: operate
  title: ''
  type: Support
  url: https://fluid.sh/contact
- group: company
  title: ''
  type: Blog
  url: https://www.clusy.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clusy.io/
- group: auth
  title: ''
  type: Security
  url: https://fluid.sh/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluid.sh/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluid.sh/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://fluid.sh/llms.txt
- group: agent
  title: ''
  type: AgentSkill
  url: https://fluid.sh/SKILL.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clusy-io
- group: docs
  title: ''
  type: Guides
  url: https://fluid.sh/guides
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/Fpf9ntG8kD
- group: other
  title: ''
  type: X
  url: https://x.com/fluid_sh
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fluid-compute/
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/fluid
created: '2026-12-16'
description: 'Fluid (fluid.sh) is a compute product built by Clusy Inc., a venture-backed San Francisco startup backed by Y Combinator and Founders, Inc. It provides persistent GPU sandboxes for Python and AI training: you can run training, fine-tuning and simulations on spot or managed GPUs, pause a running Python job, free the GPU and resume later from a saved checkpoint. A job can also move between GPUs and clouds through live migration. Developers use it through the Fluid CLI, a web app, an agent SKILL.md for coding agents, and published docs and llms.txt.'
image: https://fluid.sh/opengraph-image?v=2
json_schemas:
- name: Accepted
  property_count: 5
  slug: fluid-sh-accepted
- name: Quote
  property_count: 5
  slug: fluid-sh-quote
- name: Submitted
  property_count: 8
  slug: fluid-sh-submitted
- name: Upload
  property_count: 5
  slug: fluid-sh-upload
- name: UsageReport
  property_count: 6
  slug: fluid-sh-usage-report
- name: Usage
  property_count: 4
  slug: fluid-sh-usage
jsonld:
- class_count: 43
  name: Fluid Sh Context
  property_count: 117
  slug: fluid-sh-context
layout: provider
mcp_servers:
- description: Fluid's own MCP server ships inside the Fluid CLI and runs locally over stdio as `fluid mcp`. `fluid setup` registers it user-wide with Claude Code and Codex; for any other MCP client the provider's S
  name: Fluid MCP server
  slug: fluid-mcp-server
modified: '2026-12-16'
name: Fluid
nav: Providers
network: true
overview: 'Fluid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Before a job API, Identity API, Jobs API, and 4 more. Tagged areas include Company, GPU Compute, AI Infrastructure, Machine Learning Training, and Cloud Computing.


  The Fluid catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fluid''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, pricing, and 46 more developer resources.'
plans:
- name: Fluid Plans Pricing
  plan_count: 3
  slug: fluid-sh-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 7
  name: Fluid Rate Limits
  slug: fluid-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Fluid API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 6
    warn: 8
  slug: fluid-sh-rules
score:
  band: exemplar
  composite: 73.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.51
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.6
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 81.6
    developer_ergonomics: 64.5
    discoverability: 81.7
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fluid Authentication
  slug: fluid-sh-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fluid Domain Security
  slug: fluid-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fluid Vulnerability Disclosure
  slug: fluid-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fluid Trust Center
  slug: fluid-sh-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: fluid-sh-manage-secrets
  slug: fluid-sh-manage-secrets
  url: https://artifacts.apis.io/fluid-sh/skills/fluid-sh-manage-secrets.md
- name: fluid
  slug: fluid-sh-provider-skill
  url: https://artifacts.apis.io/fluid-sh/skills/fluid-sh-provider-skill.md
- name: fluid-sh-run-a-gpu-job
  slug: fluid-sh-run-a-gpu-job
  url: https://artifacts.apis.io/fluid-sh/skills/fluid-sh-run-a-gpu-job.md
- name: fluid-sh-suspend-resume-move-a-job
  slug: fluid-sh-suspend-resume-move-a-job
  url: https://artifacts.apis.io/fluid-sh/skills/fluid-sh-suspend-resume-move-a-job.md
- name: fluid-sh-track-compute-spend
  slug: fluid-sh-track-compute-spend
  url: https://artifacts.apis.io/fluid-sh/skills/fluid-sh-track-compute-spend.md
slug: fluid-sh
tags:
- Company
- GPU Compute
- AI Infrastructure
- Machine Learning Training
- Cloud Computing
- Python
- Check Pointing
- Y Combinator
website: https://fluid.sh/
---
