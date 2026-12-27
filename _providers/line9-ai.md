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
  band: agent-aware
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
    mcp_server: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MCP (Message Connector Protocol) allows chat applications like Claude and ChatGPT to generate diagrams via Line9. Endpoint: https://mcp.line9.ai/mcp'
  name: Line9 MCP API
  slug: line9-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/line9-ai/plans/line9-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/line9-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/line9-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/line9-ai/cli/line9-ai-cli.yml
  title: ''
  type: CLI
  url: cli/line9-ai-cli.yml
- group: agent
  href: https://artifacts.apis.io/line9-ai/llms/line9-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/line9-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/line9-ai/well-known/line9-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/line9-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/line9-ai/hosts/line9-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/line9-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/line9-ai/vendors/line9-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/line9-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://line9.ai/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://line9.ai/app/team
- group: auth
  href: https://artifacts.apis.io/line9-ai/security/line9-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/line9-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://line9.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://line9.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://line9.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://line9.ai/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://line9.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://line9.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://line9.ai/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://line9.ai/blog
coverage:
  checked: '2026-11-17'
  detail: No OpenAPI or other machine‑readable contract was found for the MCP endpoint despite probing common spec URLs.
  evidence:
  - status: 404
    url: https://mcp.line9.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Line9 provides an AI‑enhanced flowchart creation platform that lets users generate, edit, and publish process diagrams automatically. Integrated with popular AI chat models like Claude and ChatGPT, it offers a web editor, CLI, and API for creating Mermaid‑style diagrams, applying professional layouts, and exporting high‑quality SVG or PNG images. The service includes a free tier and a Pro subscription with team collaboration, watermark‑free exports, and advanced theming.
image: https://line9.ai/images/og-home.png
layout: provider
modified: '2026-11-17'
name: Line9
nav: Providers
network: true
overview: 'Line9 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Diagramming, Flowcharts, Automation, and Collaboration.


  Line9''s developer surface includes CLI, documentation, API reference, getting-started guide, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Line9 Plans Pricing
  plan_count: 2
  slug: line9-ai-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 27.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/line9-ai/line9-ai-2026-12-08T224747.png
security:
- kind: domain-security
  name: Line9 Domain Security
  slug: line9-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: line9-ai
tags:
- Artificial Intelligence
- Diagramming
- Flowcharts
- Automation
- Collaboration
- Company
website: https://line9.ai/
---
