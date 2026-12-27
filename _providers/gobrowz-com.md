---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Browz API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Browz API
  slug: gobrowz-com-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/gobrowz-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/gobrowz-com/plans/gobrowz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gobrowz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gobrowz-com/rules/gobrowz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gobrowz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gobrowz-com/json-ld/gobrowz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gobrowz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gobrowz-com/vocabulary/gobrowz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gobrowz-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gobrowz-com/data-model/gobrowz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gobrowz-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/gobrowz-com/cli/gobrowz-com-cli.yml
  title: ''
  type: CLI
  url: cli/gobrowz-com-cli.yml
- group: design
  href: https://artifacts.apis.io/gobrowz-com/conformance/gobrowz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gobrowz-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gobrowz-com/llms/gobrowz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gobrowz-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gobrowz-com/mcp/gobrowz-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gobrowz-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gobrowz-com/well-known/gobrowz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gobrowz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gobrowz-com/hosts/gobrowz-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gobrowz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gobrowz-com/vendors/gobrowz-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gobrowz-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gobrowz.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gobrowz.com/
- group: auth
  title: ''
  type: Security
  url: https://gobrowz.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gobrowz.com/privacy
- group: start
  title: ''
  type: Login
  url: https://gobrowz.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gobrowz.com/developers
- group: auth
  href: https://artifacts.apis.io/gobrowz-com/security/gobrowz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gobrowz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gobrowz-com/security/gobrowz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gobrowz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gobrowz.com
- group: docs
  title: ''
  type: Documentation
  url: https://gobrowz.com/docs/ai-agents
- group: docs
  title: ''
  type: APIReference
  url: https://gobrowz.com/openapi/local-api.json
- group: commercial
  title: ''
  type: Pricing
  url: https://gobrowz.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://gobrowz.com/blog
- group: operate
  title: ''
  type: Support
  url: https://gobrowz.com/help
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://gobrowz.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Browz provides a secure anti-detect browser designed for both human users and AI agents. It enables isolated browser profiles with separate cookies, storage, and proxies, allowing agencies, e‑commerce sellers, QA teams, researchers, and AI agents to operate without cross‑contamination. Features include local API, CLI, MCP, and RPA integration, a built‑in token‑based authentication system, and extensive automation capabilities, all running on‑device with privacy‑first architecture.
image: https://gobrowz.com/assets/share-card-20261129.png
json_schemas:
- name: PostApiV1CredentialAddRequest
  property_count: 5
  slug: gobrowz-com-post-api-v1-credential-add-request
- name: PostApiV1CredentialFillRequest
  property_count: 4
  slug: gobrowz-com-post-api-v1-credential-fill-request
- name: PostApiV1ProfileBrowserSettingsSetRequest
  property_count: 1
  slug: gobrowz-com-post-api-v1-profile-browser-settings-set-request
- name: PostApiV1ProfileCookiesImportRequest
  property_count: 2
  slug: gobrowz-com-post-api-v1-profile-cookies-import-request
- name: PostApiV1ProfileCookiesStageRequest
  property_count: 1
  slug: gobrowz-com-post-api-v1-profile-cookies-stage-request
- name: PostApiV1ProxyCreateRequest
  property_count: 3
  slug: gobrowz-com-post-api-v1-proxy-create-request
jsonld:
- class_count: 42
  name: Gobrowz Com Context
  property_count: 24
  slug: gobrowz-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gobrowz.com.
  name: Browz MCP Server
  slug: gobrowz-com-mcp-yml
modified: '2026-12-23'
name: Browz
nav: Providers
network: true
overview: 'Browz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Anti-Detect, AI Agents, Browser Automation, and Privacy.


  The Browz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Browz''s developer surface includes CLI, documentation, API reference, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Browz Plans Pricing
  plan_count: 4
  slug: gobrowz-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Browz API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: gobrowz-com-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 41.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.1
    discoverability: 66.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Browz Domain Security
  slug: gobrowz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Browz Vulnerability Disclosure
  slug: gobrowz-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: gobrowz-com
tags:
- Company
- Anti-Detect
- AI Agents
- Browser Automation
- Privacy
website: https://gobrowz.com
---
