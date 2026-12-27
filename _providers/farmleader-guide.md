---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Farm Leader Guide Agentic Access
  operation_count: 8
  slug: farmleader-guide-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- description: API documented at the Guides page, providing read‑only access to guide metadata and taxonomy.
  name: Farm Leader Guide API
  slug: farm-leader-guide-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/farmleader-guide/agentic-access/farmleader-guide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/farmleader-guide-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/farmleader-guide/rules/farmleader-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/farmleader-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/farmleader-guide/vocabulary/farmleader-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/farmleader-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/farmleader-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/farmleader-guide/errors/farmleader-guide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/farmleader-guide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/farmleader-guide/conformance/farmleader-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/farmleader-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/farmleader-guide/llms/farmleader-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/farmleader-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/farmleader-guide/mcp/farmleader-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/farmleader-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/farmleader-guide/mcp/farmleader-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/farmleader-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/farmleader-guide/hosts/farmleader-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/farmleader-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/farmleader-guide/vendors/farmleader-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/farmleader-guide-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://farmleader.guide/guides
- group: docs
  title: ''
  type: APIReference
  url: https://farmleader.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/farmleader-guide/authentication/farmleader-guide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/farmleader-guide-authentication.yml
- group: auth
  href: https://artifacts.apis.io/farmleader-guide/security/farmleader-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmleader-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://farmleader.guide/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://farmleader.guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://farmleader.guide/privacy
- group: operate
  title: ''
  type: Support
  url: https://farmleader.guide/help
coverage:
  checked: '2026-11-07'
  detail: OpenAPI spec found at https://farmleader.guide/openapi.json describes a different service (bicycle.guide) and cannot be verified as owned.
  evidence:
  - status: 200
    url: https://farmleader.guide/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Farm Leader Guide provides a platform for farmers to manage and share agricultural knowledge, offering guides, tools, and resources to improve farm operations. Farming has centuries of written practice and very little of it is about managing the operation, and Farm Leader Guide aims to fill that gap with modern digital support for planning, tracking, and learning. The site hosts a library of guides, a searchable catalog, and community Q&A to help growers make informed decisions and adopt best practices.
image: https://farmleader.guide/opengraph-image-1oy18k?29435694197f5727
layout: provider
mcp_servers:
- description: Remote MCP server at farmleader.guide.
  name: Farm Leader Guide MCP Server
  slug: farmleader-guide-mcp-yml
modified: '2026-11-07'
name: Farm Leader Guide
nav: Providers
network: true
overview: 'Farm Leader Guide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Farming, Guides, and Community.


  The Farm Leader Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  Farm Leader Guide''s developer surface includes documentation, API reference, authentication, support, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Farm Leader Guide API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: farmleader-guide-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 30.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 27.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Farm Leader Guide Authentication
  slug: farmleader-guide-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Farm Leader Guide Domain Security
  slug: farmleader-guide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: farmleader-guide
  slug: farmleader-guide
  url: https://artifacts.apis.io/farmleader-guide/skills/farmleader-guide.md
slug: farmleader-guide
tags:
- Company
- Agriculture
- Farming
- Guides
- Community
website: https://farmleader.guide/
---
