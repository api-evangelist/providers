---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: DeepTrail Agentic Access
  operation_count: 7
  slug: deeptrail-io-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://deeptrail.io/api/v1
  baseurl_source: declared
  description: The Investigations API from DeepTrail, for investigations.
  name: DeepTrail Investigations API
  slug: deeptrail-io-investigations-api
- baseURL: https://deeptrail.io/api/v1
  baseurl_source: declared
  description: The Tools API from DeepTrail, for tools.
  name: DeepTrail Tools API
  slug: deeptrail-io-tools-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/deeptrail-io/agentic-access/deeptrail-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deeptrail-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/deeptrail-io/rate-limits/deeptrail-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deeptrail-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deeptrail-io/plans/deeptrail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deeptrail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/rules/deeptrail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/deeptrail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/json-ld/deeptrail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deeptrail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/deeptrail-io/vocabulary/deeptrail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deeptrail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/deeptrail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/data-model/deeptrail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deeptrail-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/deeptrail-io/cli/deeptrail-io-cli.yml
  title: ''
  type: CLI
  url: cli/deeptrail-io-cli.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/conventions/deeptrail-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/deeptrail-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/conventions/deeptrail-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deeptrail-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/deeptrail-io/lifecycle/deeptrail-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/deeptrail-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/lifecycle/deeptrail-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deeptrail-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/errors/deeptrail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deeptrail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deeptrail-io/conformance/deeptrail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deeptrail-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/deeptrail-io/overlays/deeptrail-io-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deeptrail-io-agent-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deeptrail-io/llms/deeptrail-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deeptrail-io-llms.txt
- group: build
  href: https://artifacts.apis.io/deeptrail-io/mcp/deeptrail-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/deeptrail-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/deeptrail-io/mcp/deeptrail-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deeptrail-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/deeptrail-io/hosts/deeptrail-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/deeptrail-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/deeptrail-io/vendors/deeptrail-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/deeptrail-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/deeptrail-io/packages/deeptrail-io-packages.yml
  title: ''
  type: SDKs
  url: packages/deeptrail-io-packages.yml
- group: build
  href: https://artifacts.apis.io/deeptrail-io/packages/deeptrail-io-packages.yml
  title: ''
  type: Packages
  url: packages/deeptrail-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/deeptrail-io/authentication/deeptrail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deeptrail-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deeptrail-io/security/deeptrail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deeptrail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deeptrail.io/
- group: docs
  title: ''
  type: Documentation
  url: https://deeptrail.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://deeptrail.io/docs/API.md
- group: company
  title: ''
  type: Blog
  url: https://deeptrail.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://deeptrail.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://deeptrail.io/signup
- group: start
  title: ''
  type: Login
  url: https://deeptrail.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deeptrail.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://deeptrail.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deeptrailio
- group: other
  title: ''
  type: Enterprise
  url: https://enterprise.deeptrail.io/
created: '2026-12-24'
description: DeepTrail is an AI investigator for online profiles, developed by Shenzhen Ques Technology Co., Ltd. Starting from a public profile link, a username and its platform, a relevant webpage, or a name with context, its AI agents follow public clues, cross-check sources and map profiles, connections and activity across social media and the web, keeping supporting evidence attached to each finding. The DeepTrail API (v1, Bearer API key) exposes evidence-backed investigations and public lookup tools, with an OpenAPI 3.1 description, a Python SDK and CLI, a local stdio MCP server and a downloadable agent skill.
image: https://deeptrail.io/og.png
json_schemas:
- name: WebsiteV2InvestigationOutput
  property_count: 11
  slug: deeptrail-io-investigation-output
jsonld:
- class_count: 23
  name: Deeptrail Io Context
  property_count: 26
  slug: deeptrail-io-context
layout: provider
mcp_servers:
- description: Official local stdio MCP server shipped by DeepTrail as an extra of its Python SDK (deeptrail[mcp]), launched with `deeptrail mcp` and authenticated with DEEPTRAIL_API_KEY. It exposes public lookup to
  name: DeepTrail MCP Server
  slug: deeptrail-mcp-server
modified: '2026-12-24'
name: DeepTrail
nav: Providers
network: true
overview: 'DeepTrail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Investigations API and Tools API. Tagged areas include Company, OSINT, Online Investigations, Social Media, and Artificial Intelligence.


  The DeepTrail catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DeepTrail''s developer surface includes CLI, authentication, documentation, API reference, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: DeepTrail Plans Pricing
  plan_count: 3
  slug: deeptrail-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: DeepTrail Rate Limits
  slug: deeptrail-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: DeepTrail API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 2
  slug: deeptrail-io-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.56
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DeepTrail Authentication
  slug: deeptrail-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DeepTrail Domain Security
  slug: deeptrail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: deeptrail-public-lookup
  slug: deeptrail-io-public-lookup
  url: https://artifacts.apis.io/deeptrail-io/skills/deeptrail-io-public-lookup.md
- name: deeptrail-run-investigation
  slug: deeptrail-io-run-investigation
  url: https://artifacts.apis.io/deeptrail-io/skills/deeptrail-io-run-investigation.md
slug: deeptrail-io
tags:
- Company
- OSINT
- Online Investigations
- Social Media
- Artificial Intelligence
- AI Agents
- Profile Lookup
- MCP
website: https://deeptrail.io/
---
