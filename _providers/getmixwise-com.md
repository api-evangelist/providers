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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MixWise provides a cocktail recommendation API documented on its website. No machine‑readable contract was found despite probing common OpenAPI locations and the documented MCP endpoint.
  name: MixWise API
  slug: mixwise-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/getmixwise-com/llms/getmixwise-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmixwise-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getmixwise-com/mcp/getmixwise-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getmixwise-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/getmixwise-com/hosts/getmixwise-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmixwise-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmixwise-com/vendors/getmixwise-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmixwise-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmixwise.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmixwise.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.getmixwise.com/learn/guides/shake-vs-stir
- group: auth
  href: https://artifacts.apis.io/getmixwise-com/security/getmixwise-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmixwise-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmixwise.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.getmixwise.com/learn/guides/shake-vs-stir
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: MixWise is a free cocktail tool that matches drinks to the bottles already in your cabinet. It helps users discover what they can pour tonight and suggests extra ingredients to unlock more cocktail options, providing a smarter way to make cocktails at home.
image: https://www.getmixwise.com/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.getmixwise.com.
  name: MixWise MCP Server
  slug: getmixwise-com-mcp-yml
modified: '2026-11-10'
name: MixWise
nav: Providers
network: true
overview: 'MixWise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cocktail, Beverages, Home Bar, and Mixology.


  MixWise''s developer surface includes documentation and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getmixwise-com/getmixwise-com-2026-12-08T212129.png
security:
- kind: domain-security
  name: MixWise Domain Security
  slug: getmixwise-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getmixwise-com
tags:
- Cocktail
- Beverages
- Home Bar
- Mixology
website: https://getmixwise.com/
---
