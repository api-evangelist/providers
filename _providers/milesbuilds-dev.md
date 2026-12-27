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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Miles builds Agentic Access
  operation_count: 5
  slug: milesbuilds-dev-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://milesbuilds.dev
  baseurl_source: declared
  description: The search API from Miles builds, for search.
  name: Miles builds Search API
  slug: milesbuilds-dev-search-api
- baseURL: https://milesbuilds.dev
  baseurl_source: declared
  description: The wall API from Miles builds, for wall.
  name: Miles builds Wall API
  slug: milesbuilds-dev-wall-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/milesbuilds-dev/agentic-access/milesbuilds-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/milesbuilds-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/milesbuilds-dev/rate-limits/milesbuilds-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/milesbuilds-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/rules/milesbuilds-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/milesbuilds-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/json-ld/milesbuilds-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/milesbuilds-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/vocabulary/milesbuilds-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/milesbuilds-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/milesbuilds-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/data-model/milesbuilds-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/milesbuilds-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/milesbuilds-dev/cli/milesbuilds-dev-cli.yml
  title: ''
  type: CLI
  url: cli/milesbuilds-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/conventions/milesbuilds-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/milesbuilds-dev-conventions.yml
- group: operate
  href: https://artifacts.apis.io/milesbuilds-dev/lifecycle/milesbuilds-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/milesbuilds-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/lifecycle/milesbuilds-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/milesbuilds-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/errors/milesbuilds-dev-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/milesbuilds-dev-error-codes.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/errors/milesbuilds-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/milesbuilds-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/milesbuilds-dev/conformance/milesbuilds-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/milesbuilds-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/milesbuilds-dev/overlays/milesbuilds-dev-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/milesbuilds-dev-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/milesbuilds-dev/llms/milesbuilds-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/milesbuilds-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/milesbuilds-dev/mcp/milesbuilds-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/milesbuilds-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/milesbuilds-dev/mcp/milesbuilds-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/milesbuilds-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/milesbuilds-dev/well-known/milesbuilds-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/milesbuilds-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/milesbuilds-dev/hosts/milesbuilds-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/milesbuilds-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/milesbuilds-dev/integrations/milesbuilds-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/milesbuilds-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/milesbuilds-dev/vendors/milesbuilds-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/milesbuilds-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/milesbuilds-dev/packages/milesbuilds-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/milesbuilds-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/milesbuilds-dev/packages/milesbuilds-dev-packages.yml
  title: ''
  type: Packages
  url: packages/milesbuilds-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://milesbuilds.dev/
- group: auth
  href: https://artifacts.apis.io/milesbuilds-dev/security/milesbuilds-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/milesbuilds-dev-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://milesbuilds.dev/developers
- group: docs
  title: ''
  type: Documentation
  url: https://milesbuilds.dev/developers
- group: company
  title: ''
  type: Blog
  url: https://milesbuilds.dev/blog
- group: other
  title: ''
  type: RSSFeed
  url: https://milesbuilds.dev/blog/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/milesbuildsdev
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/milesbuildsdev/milesbuilds
- group: operate
  title: ''
  type: Support
  url: https://milesbuilds.dev/about#contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://milesbuilds.dev/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/MilesBuilds
created: '2026-12-24'
description: 'Miles builds (milesbuilds.dev) is a solo developer''s studio publishing small, free security tools for people who ship code, focused on GitHub Actions and software supply-chain hygiene. Tools include Pin Check, which pins workflow uses: lines to full commit SHAs, ''How cooked is your repo?'', which scores a public repository''s Actions exposure, the Workflow Wall ranking of popular repositories, and Vibe App Preflight, a pre-launch checklist for AI-built apps. A keyless, read-only REST API, remote MCP servers, a CLI and agent skills expose the same public data.'
image: https://milesbuilds.dev/assets/og.png
json_schemas:
- name: AskRequest
  property_count: 2
  slug: milesbuilds-dev-ask-request
- name: AskResponse
  property_count: 3
  slug: milesbuilds-dev-ask-response
- name: WallPage
  property_count: 4
  slug: milesbuilds-dev-wall-page
- name: WallRepo
  property_count: 9
  slug: milesbuilds-dev-wall-repo
jsonld:
- class_count: 6
  name: Milesbuilds Dev Context
  property_count: 21
  slug: milesbuilds-dev-context
layout: provider
mcp_servers:
- description: 'milesbuilds.dev documents two official remote MCP servers over Streamable HTTP with no auth. /mcp (dev.milesbuilds/mcp, "Miles builds: GitHub Actions security") pins GitHub Actions to commit SHAs, rea'
  name: Miles builds MCP servers
  slug: miles-builds-mcp-servers
modified: '2026-12-24'
name: Miles builds
nav: Providers
network: true
overview: 'Miles builds publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Search API and Wall API. Tagged areas include Company, Security, GitHub Actions, Supply Chain Security, and CI/CD.


  The Miles builds catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Miles builds'' developer surface includes CLI, documentation, engineering blog, support, and 31 more developer resources.'
plans:
- name: Miles builds Plans Pricing
  plan_count: 0
  slug: milesbuilds-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Miles builds Rate Limits
  slug: milesbuilds-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Miles builds API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: milesbuilds-dev-rules
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 69.6
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 31.0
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
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Miles builds Authentication
  slug: milesbuilds-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Miles builds Domain Security
  slug: milesbuilds-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: ask-the-site
  slug: milesbuilds-dev-ask-the-site
  url: https://artifacts.apis.io/milesbuilds-dev/skills/milesbuilds-dev-ask-the-site.md
- name: workflow-wall-lookup
  slug: milesbuilds-dev-workflow-wall-lookup
  url: https://artifacts.apis.io/milesbuilds-dev/skills/milesbuilds-dev-workflow-wall-lookup.md
slug: milesbuilds-dev
tags:
- Company
- Security
- GitHub Actions
- Supply Chain Security
- CI/CD
- Developer Tools
- MCP
website: https://milesbuilds.dev/
---
