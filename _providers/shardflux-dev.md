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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 5
  name: Shardflux Agentic Access
  operation_count: 128
  slug: shardflux-dev-agentic-access
  summary_line: 128 operations · 60 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: The plan catalog and the organization’s subscription.
  name: Shardflux Billing API
  slug: shardflux-dev-billing-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Write-only browser sessions scoped to a project or workspace.
  name: Shardflux Browser profiles API
  slug: shardflux-dev-browser-profiles-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: The latest and the oldest supported version of every Shardflux client package.
  name: Shardflux Client versions API
  slug: shardflux-dev-client-versions-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Outbound network policy of a project or a workspace.
  name: Shardflux Egress policy API
  slug: shardflux-dev-egress-policy-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: The limits and features the organization’s plan grants.
  name: Shardflux Entitlements API
  slug: shardflux-dev-entitlements-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: 'Send product feedback straight to the Shardflux team: what failed, confused you or is missing.'
  name: Shardflux Feedback API
  slug: shardflux-dev-feedback-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Lifecycle operations (open, suspend, resume, fork, ...) and their progress.
  name: Shardflux Operations API
  slug: shardflux-dev-operations-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: The organization an API key belongs to.
  name: Shardflux Organizations API
  slug: shardflux-dev-organizations-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: 'The API key making the request: its organization, project and tool permissions.'
  name: Shardflux Principal API
  slug: shardflux-dev-principal-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: The project an API key belongs to.
  name: Shardflux Projects API
  slug: shardflux-dev-projects-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Project secrets, their versions, and the secrets bound to a workspace.
  name: Shardflux Secrets API
  slug: shardflux-dev-secrets-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Build template versions from a recipe or an uploaded context, and look up packages and languages.
  name: Shardflux Template builds API
  slug: shardflux-dev-template-builds-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: 'Draft templates: iterate on states and test instances, then publish a version.'
  name: Shardflux Template drafts API
  slug: shardflux-dev-template-drafts-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Published templates and their versions, files, recipes and diffs.
  name: Shardflux Templates API
  slug: shardflux-dev-templates-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Short-lived tokens for the workspace tools (exec, PTY, files, git, browser) served at the workspace’s cell_endpoint, and agent sessions.
  name: Shardflux Tool tokens API
  slug: shardflux-dev-tool-tokens-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Metered usage, estimates, grants and spend of an organization or a workspace.
  name: Shardflux Usage and spend API
  slug: shardflux-dev-usage-and-spend-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Persistent volumes shared between workspaces of a project.
  name: Shardflux Volumes API
  slug: shardflux-dev-volumes-api
- baseURL: https://api.shardflux.dev
  baseurl_source: declared
  description: Open workspaces by key, and suspend, resume, snapshot, fork, reset or close them.
  name: Shardflux Workspaces API
  slug: shardflux-dev-workspaces-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/shardflux-dev/capabilities/shardflux-dev-capability-edges.yml
  title: Shardflux Business Capability Map
  type: CapabilityMap
  url: capabilities/shardflux-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shardflux-dev/agentic-access/shardflux-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shardflux-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shardflux-dev/plans/shardflux-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shardflux-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shardflux-dev/rules/shardflux-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/shardflux-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/shardflux-dev/json-ld/shardflux-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shardflux-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/shardflux-dev/vocabulary/shardflux-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shardflux-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shardflux-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shardflux-dev/data-model/shardflux-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shardflux-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://shardflux.dev/security
- group: design
  href: https://artifacts.apis.io/shardflux-dev/errors/shardflux-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shardflux-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shardflux-dev/conformance/shardflux-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shardflux-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shardflux-dev/llms/shardflux-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shardflux-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/shardflux-dev/well-known/shardflux-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shardflux-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/shardflux-dev/well-known/shardflux-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shardflux-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/shardflux-dev/hosts/shardflux-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shardflux-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/shardflux-dev/vendors/shardflux-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shardflux-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shardfluxdev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shardflux.dev/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shardflux.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.shardflux.dev`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shardflux.dev/reference/cli
- group: auth
  href: https://artifacts.apis.io/shardflux-dev/authentication/shardflux-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shardflux-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shardflux-dev/security/shardflux-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shardflux-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shardflux-dev/security/shardflux-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shardflux-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shardflux.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shardflux.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shardflux.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://shardflux.dev/security
created: '2026-11-24'
description: Shardflux provides serverless virtual machines for AI agents within products, offering a persistent per‑customer compute instance that is opened by a key, scales to zero when idle, and retains state. The platform enables developers to embed autonomous agents that require reliable, stateful compute without managing lifecycle code, simplifying deployment and reducing operational overhead for AI‑driven applications.
image: https://shardflux.dev/og.png
json_schemas:
- name: Operation
  property_count: 14
  slug: shardflux-dev-operation
- name: ResizeResult
  property_count: 7
  slug: shardflux-dev-resize-result
- name: SpendCap
  property_count: 14
  slug: shardflux-dev-spend-cap
- name: Template recipe v2 (shardflux.template-recipe.v2)
  property_count: 6
  slug: shardflux-dev-template-recipe-v2
- name: Volume
  property_count: 20
  slug: shardflux-dev-volume
- name: Workspace
  property_count: 41
  slug: shardflux-dev-workspace
jsonld:
- class_count: 55
  name: Shardflux Dev Context
  property_count: 237
  slug: shardflux-dev-context
layout: provider
modified: '2026-11-24'
name: Shardflux
nav: Providers
network: true
overview: 'Shardflux publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Billing API, Browser profiles API, Client versions API, and 15 more. Tagged areas include Serverless Compute, AI Agents, GPU Rendering, Developer Tools, and Cloud Infrastructure.


  The Shardflux catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shardflux''s developer surface includes getting-started guide, documentation, API reference, authentication, support, and 23 more developer resources.'
plans:
- name: Shardflux Plans Pricing
  plan_count: 4
  slug: shardflux-dev-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Shardflux API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 12
  slug: shardflux-dev-rules
score:
  band: strong
  composite: 56.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 49.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.89
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 50.6
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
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
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Shardflux Authentication
  slug: shardflux-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shardflux Domain Security
  slug: shardflux-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Shardflux Vulnerability Disclosure
  slug: shardflux-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: shardflux-dev-attach-volume
  slug: shardflux-dev-attach-volume
  url: https://artifacts.apis.io/shardflux-dev/skills/shardflux-dev-attach-volume.md
- name: shardflux-dev-manage-operation
  slug: shardflux-dev-manage-operation
  url: https://artifacts.apis.io/shardflux-dev/skills/shardflux-dev-manage-operation.md
- name: shardflux-dev-request-template-build
  slug: shardflux-dev-request-template-build
  url: https://artifacts.apis.io/shardflux-dev/skills/shardflux-dev-request-template-build.md
slug: shardflux-dev
tags:
- Serverless Compute
- AI Agents
- GPU Rendering
- Developer Tools
- Cloud Infrastructure
website: https://shardflux.dev/
---
