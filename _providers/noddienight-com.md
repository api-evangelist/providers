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
    mcp_registry_listing: hosted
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Noddie Night provides a set of MCP tools accessible via its MCP endpoint. Documentation is available at the Connect page.
  name: Noddie Night API
  slug: noddie-night-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/noddienight-com/security/noddienight-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/noddienight-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/noddienight-com/llms/noddienight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noddienight-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/noddienight-com/mcp/noddienight-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noddienight-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/noddienight-com/well-known/noddienight-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/noddienight-com-security.txt
- group: agent
  href: https://artifacts.apis.io/noddienight-com/well-known/noddienight-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noddienight-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/noddienight-com/hosts/noddienight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noddienight-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noddienight.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noddienight.com/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://noddienight.com/blog/
- group: auth
  href: https://artifacts.apis.io/noddienight-com/security/noddienight-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/noddienight-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noddienight-com/security/noddienight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noddienight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noddienight.com/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found; only MCP endpoint is documented.
  evidence:
  - status: 0
    url: https://api.noddienight.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Noddie Night sells a ready‑to‑drink herbal sleep beverage made from five botanicals—chamomile, valerian root, skullcap, ashwagandha, and blue vervain—formulated without melatonin or caffeine. The product is marketed to adults 18 + in the United States as a nightly ritual to help wind down and fall asleep. It is vegan‑friendly, bottled in the USA, and shipped free to US addresses.
image: https://noddienight.com/assets/img/og-cover.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at noddienight.com.
  name: noddienight-com MCP Server
  slug: noddienight-com-mcp-yml
modified: '2026-11-19'
name: noddienight-com
nav: Providers
network: true
overview: 'noddienight-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Herbal Supplement, Sleep Drink, Nightcap, Vegan, and Dietary Supplement.


  noddienight-com''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: noddienight-com Domain Security
  slug: noddienight-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: noddienight-com Vulnerability Disclosure
  slug: noddienight-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: noddienight-com
tags:
- Herbal Supplement
- Sleep Drink
- Nightcap
- Vegan
- Dietary Supplement
- US Shipping
website: https://noddienight.com/
---
