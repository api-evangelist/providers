---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Uniscript carousel creation tool
  name: Uniscript API
  slug: uniscript-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/uniscript-app/conformance/uniscript-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uniscript-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/uniscript-app/llms/uniscript-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uniscript-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/uniscript-app/mcp/uniscript-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uniscript-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uniscript-app/well-known/uniscript-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uniscript-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/uniscript-app/hosts/uniscript-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uniscript-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/uniscript-app/vendors/uniscript-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uniscript-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uniscript-app/security/uniscript-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniscript-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uniscript.app/
- group: docs
  title: ''
  type: Documentation
  url: https://uniscript.app/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://uniscript.app/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uniscript.app/terms_en.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uniscript.app/privacy_en.html
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://uniscript.app/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Uniscript provides an AI-powered carousel creation tool for TikTok and Instagram, allowing users to generate fully designed slide decks from a simple topic or video link. The service offers multi‑language support, a built‑in photo bank of thousands of images across dozens of niches, and flexible pricing plans ranging from free starter usage to agency‑level subscriptions. Targeted at social media managers, creators, and small businesses, Uniscript aims to streamline content production and boost engagement without the need for design expertise.
image: https://uniscript.app/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at uniscript.app.
  name: Uniscript MCP Server
  slug: uniscript-app-mcp-yml
modified: '2026-11-27'
name: Uniscript
nav: Providers
network: true
overview: 'Uniscript is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Carousel, TikTok, and Instagram.


  Uniscript''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uniscript Domain Security
  slug: uniscript-app-domain-security
  summary_line: TLSv1.3 · HSTS
slug: uniscript-app
tags:
- Artificial Intelligence
- Social Media
- Carousel
- TikTok
- Instagram
website: https://uniscript.app/
---
