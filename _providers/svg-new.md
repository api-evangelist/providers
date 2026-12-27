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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: SVG.new Agentic Access
  operation_count: 5
  slug: svg-new-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- baseURL: https://svg.new
  baseurl_source: declared
  description: The Agent API from SVG.new — 5 operation(s) for agent.
  name: SVG.new Agent API
  slug: svg-new-agent-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/svg-new/agentic-access/svg-new-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/svg-new-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/svg-new/plans/svg-new-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/svg-new-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/svg-new/rules/svg-new-rules.yml
  title: ''
  type: Spectral
  url: rules/svg-new-rules.yml
- group: agent
  href: https://artifacts.apis.io/svg-new/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/svg-new/errors/svg-new-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/svg-new-problem-types.yml
- group: design
  href: https://artifacts.apis.io/svg-new/conformance/svg-new-conformance.yml
  title: ''
  type: Conformance
  url: conformance/svg-new-conformance.yml
- group: agent
  href: https://artifacts.apis.io/svg-new/llms/svg-new-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/svg-new-llms.txt
- group: agent
  href: https://artifacts.apis.io/svg-new/well-known/svg-new-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/svg-new-well-known.yml
- group: other
  href: https://artifacts.apis.io/svg-new/hosts/svg-new-hosts.yml
  title: ''
  type: Hosts
  url: hosts/svg-new-hosts.yml
- group: other
  href: https://artifacts.apis.io/svg-new/vendors/svg-new-vendors.yml
  title: ''
  type: Vendors
  url: vendors/svg-new-vendors.yml
- group: build
  href: https://artifacts.apis.io/svg-new/packages/svg-new-packages.yml
  title: ''
  type: Packages
  url: packages/svg-new-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://svg.new/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/svgnew
- group: auth
  href: https://artifacts.apis.io/svg-new/authentication/svg-new-authentication.yml
  title: ''
  type: Authentication
  url: authentication/svg-new-authentication.yml
- group: auth
  href: https://artifacts.apis.io/svg-new/security/svg-new-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svg-new-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svg.new/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://svg.new/developers
- group: docs
  title: ''
  type: Documentation
  url: https://svg.new/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://svg.new/pricing
- group: company
  title: ''
  type: Blog
  url: https://svg.new/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svg.new/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svg.new/terms
created: '2026-11-25'
description: SVG.new provides an AI-powered service that converts raster images into clean, editable SVG vector graphics. Users can upload PNG, JPG, WebP, AVIF, GIF, or BMP files up to 20 MB, and the platform automatically traces outlines, merges colors, and simplifies shapes to produce crisp SVG output. The service supports batch processing, offers export options for DXF, EPS, PDF, and integrates with AI agents like Claude and ChatGPT via MCP. Free accounts allow three conversions per day, while paid plans grant up to 1,000 conversions monthly. Documentation, pricing, and a developer portal are publicly available, and the site includes a blog, tutorials, and privacy and terms pages.
image: https://svg.new/og.png
layout: provider
modified: '2026-11-25'
name: SVG.new
nav: Providers
network: true
overview: 'SVG.new publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Image Processing, Artificial Intelligence, Vector Graphics, and Software-as-a-Service.


  The SVG.new catalog on APIs.io includes 1 Spectral governance ruleset.


  SVG.new''s developer surface includes authentication, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: SVG.new Plans Pricing
  plan_count: 2
  slug: svg-new-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: SVG.new API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: svg-new-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 45.8
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SVG.new Authentication
  slug: svg-new-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SVG.new Domain Security
  slug: svg-new-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: vectorize
  slug: svg-new-vectorize
  url: https://artifacts.apis.io/svg-new/skills/svg-new-vectorize.md
slug: svg-new
tags:
- Image Processing
- Artificial Intelligence
- Vector Graphics
- Software-as-a-Service
website: https://svg.new/
---
