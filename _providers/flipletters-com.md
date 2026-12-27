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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: FlipLetters Agentic Access
  operation_count: 17
  slug: flipletters-com-agentic-access
  summary_line: 17 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Cloud render, teams, workspaces, and API keys for FlipLetters.
  name: FlipLetters API
  slug: flipletters-api
- baseURL: https://app.flipletters.com
  baseurl_source: declared
  description: Spec and docs on flipletters.com
  name: FlipLetters Discovery API
  slug: flipletters-com-discovery-api
- baseURL: https://app.flipletters.com
  baseurl_source: declared
  description: Mint/revoke flk_ keys (Firebase session only)
  name: FlipLetters Keys API
  slug: flipletters-com-keys-api
- baseURL: https://app.flipletters.com
  baseurl_source: declared
  description: Schedule/draft/post via a connected Postiz
  name: FlipLetters Postiz API
  slug: flipletters-com-postiz-api
- baseURL: https://app.flipletters.com
  baseurl_source: declared
  description: 'Cloud MP4 export (scope: render)'
  name: FlipLetters Render API
  slug: flipletters-com-render-api
- baseURL: https://app.flipletters.com
  baseurl_source: declared
  description: 'Shared template library (scope: team)'
  name: FlipLetters Teams API
  slug: flipletters-com-teams-api
- baseURL: https://app.flipletters.com
  baseurl_source: declared
  description: Agency projects and Postiz destinations
  name: FlipLetters Workspaces API
  slug: flipletters-com-workspaces-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/flipletters-com/capabilities/flipletters-com-capability-edges.yml
  title: FlipLetters Business Capability Map
  type: CapabilityMap
  url: capabilities/flipletters-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flipletters-com/agentic-access/flipletters-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flipletters-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/flipletters-com/plans/flipletters-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flipletters-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flipletters-com/rules/flipletters-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flipletters-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flipletters-com/json-ld/flipletters-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flipletters-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/flipletters-com/vocabulary/flipletters-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flipletters-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flipletters-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flipletters-com/data-model/flipletters-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flipletters-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/flipletters-com/errors/flipletters-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flipletters-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flipletters-com/conformance/flipletters-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flipletters-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flipletters-com/llms/flipletters-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flipletters-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/flipletters-com/mcp/flipletters-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flipletters-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flipletters-com/well-known/flipletters-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flipletters-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flipletters-com/hosts/flipletters-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flipletters-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flipletters-com/vendors/flipletters-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flipletters-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flipletters.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flipletters.com/privacy
- group: auth
  href: https://artifacts.apis.io/flipletters-com/authentication/flipletters-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flipletters-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flipletters-com/security/flipletters-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipletters-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flipletters.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flipletters.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://flipletters.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://flipletters.com/blog
- group: company
  title: ''
  type: About
  url: https://flipletters.com/about
created: '2026-11-08'
description: FlipLetters is a web app that turns typed text and uploaded images into split‑flap and flip‑dot board animation videos, complete with synthesized mechanical click sound synced to every flip. It runs at app.flipletters.com, ships six board styles (station boards, flip‑dot matrices, color‑flap art boards, a desk marquee, and framed announcement boards), and is built by Terahertz Inc. The service offers free and premium plans, with pricing details on its site.
image: https://flipletters.com/examples/posters/trainboard.jpg
jsonld:
- class_count: 1
  name: Flipletters Com Context
  property_count: 3
  slug: flipletters-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.flipletters.com requiring an API key.
  name: FlipLetters MCP Server
  slug: flipletters-com-mcp-yml
modified: '2026-11-08'
name: FlipLetters
nav: Providers
network: true
overview: 'FlipLetters publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Discovery API, Keys API, Postiz API, and 4 more. Tagged areas include Animation, Web App, Split-Flap, Flip-Dot, and Free.


  The FlipLetters catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlipLetters'' developer surface includes authentication, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: FlipLetters Plans Pricing
  plan_count: 3
  slug: flipletters-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: FlipLetters API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 2
  slug: flipletters-com-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flipletters-com/flipletters-com-2026-12-08T205929.png
security:
- kind: authentication
  name: FlipLetters Authentication
  slug: flipletters-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FlipLetters Domain Security
  slug: flipletters-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: flipletters-com-manage-keys
  slug: flipletters-com-manage-keys
  url: https://artifacts.apis.io/flipletters-com/skills/flipletters-com-manage-keys.md
- name: flipletters-com-render-job
  slug: flipletters-com-render-job
  url: https://artifacts.apis.io/flipletters-com/skills/flipletters-com-render-job.md
slug: flipletters-com
tags:
- Animation
- Web App
- Split-Flap
- Flip-Dot
- Free
- Premium
website: https://flipletters.com/
---
