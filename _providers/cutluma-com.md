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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CutLuma Agentic Access
  operation_count: 12
  slug: cutluma-com-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- description: Public API for CutLuma video editing tools
  name: CutLuma API
  slug: cutluma-api
- baseURL: https://cutluma.com
  baseurl_source: declared
  description: The CutLuma Public API API from CutLuma — 1 operation(s) for cutluma public api.
  name: CutLuma CutLuma Public API
  slug: cutluma-com-cutluma-public-api-api
- baseURL: https://cutluma.com
  baseurl_source: declared
  description: The Llms Full.txt API from CutLuma — 1 operation(s) for llms full.txt.
  name: CutLuma Llms Full.txt API
  slug: cutluma-com-llms-full-txt-api
- baseURL: https://cutluma.com
  baseurl_source: declared
  description: The Llms.txt API from CutLuma — 1 operation(s) for llms.txt.
  name: CutLuma Llms.txt API
  slug: cutluma-com-llms-txt-api
- baseURL: https://cutluma.com
  baseurl_source: declared
  description: The Oembed API from CutLuma — 1 operation(s) for oembed.
  name: CutLuma Oembed API
  slug: cutluma-com-oembed-api
- baseURL: https://cutluma.com
  baseurl_source: declared
  description: The Public API from CutLuma — 8 operation(s) for public.
  name: CutLuma Public API
  slug: cutluma-com-public-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/cutluma-com/agentic-access/cutluma-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cutluma-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cutluma-com/plans/cutluma-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cutluma-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cutluma-com/rules/cutluma-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cutluma-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cutluma-com/conformance/cutluma-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cutluma-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cutluma-com/llms/cutluma-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cutluma-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cutluma-com/mcp/cutluma-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cutluma-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cutluma-com/well-known/cutluma-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cutluma-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cutluma-com/hosts/cutluma-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cutluma-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cutluma-com/vendors/cutluma-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cutluma-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cutluma.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cutluma.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cutluma.com/pricing
- group: start
  title: ''
  type: Login
  url: https://cutluma.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://cutluma.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://cutluma.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/cutluma-com/security/cutluma-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cutluma-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cutluma.com/
created: '2026-11-04'
description: CutLuma provides a free online video editor that runs entirely in the browser, offering AI-powered tools such as Magic Clips, one‑click video translation, AI captions in 17 languages, and template‑driven video creation. Users can paste YouTube links to generate short clips, design videos with AI assistance, and export up to 4K resolution without credit‑card requirements. The platform supports multiple languages and includes features like screen recording, subtitle generation, and a rich library of animated templates, making video production accessible to creators of all skill levels.
image: https://cutluma.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at cutluma.com.
  name: CutLuma MCP Server
  slug: cutluma-com-mcp-yml
modified: '2026-11-04'
name: CutLuma
nav: Providers
network: true
overview: 'CutLuma publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including CutLuma Public API, Llms Full.txt API, Llms.txt API, and 3 more. Tagged areas include Video Editing, Artificial Intelligence, Free, Online, and Multilingual.


  The CutLuma catalog on APIs.io includes 1 Spectral governance ruleset.


  CutLuma''s developer surface includes pricing, documentation, API reference, and 14 more developer resources.'
plans:
- name: CutLuma Plans Pricing
  plan_count: 5
  slug: cutluma-com-plans-pricing
- name: CutLuma Plans
  plan_count: 4
  slug: cutluma-com-plans
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: CutLuma API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: cutluma-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 36.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: CutLuma Domain Security
  slug: cutluma-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cutluma-com
tags:
- Video Editing
- Artificial Intelligence
- Free
- Online
- Multilingual
- Company
website: https://cutluma.com/
---
