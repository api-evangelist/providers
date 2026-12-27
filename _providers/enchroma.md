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
    agentic_commerce: platform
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
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Enchroma services
  name: Enchroma GraphQL API
  slug: enchroma-graphql-api
artifact_total: 3
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enchroma.com/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enchroma.com/pages/privacy
- group: agent
  href: https://artifacts.apis.io/enchroma/llms/enchroma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enchroma-llms.txt
- group: agent
  href: https://artifacts.apis.io/enchroma/mcp/enchroma-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/enchroma-mcp.yml
- group: agent
  href: https://artifacts.apis.io/enchroma/well-known/enchroma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enchroma-well-known.yml
- group: other
  href: https://artifacts.apis.io/enchroma/hosts/enchroma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enchroma-hosts.yml
- group: other
  href: https://artifacts.apis.io/enchroma/vendors/enchroma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enchroma-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.enchroma.com/support/home
- group: start
  title: ''
  type: Login
  url: https://enchroma.com/account/login
- group: auth
  href: https://artifacts.apis.io/enchroma/security/enchroma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enchroma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enchroma.com
- group: operate
  title: ''
  type: Contact
  url: https://enchroma.com/pages/contact-us
- group: other
  title: ''
  type: MediaKit
  url: https://enchroma.com/pages/media-kit
created: '2026-12-01'
description: EnChroma is a company that designs and sells color‑correcting glasses and lens technology to help people with color vision deficiency see the world more accurately. Their patented technology filters light to enhance color perception, and they offer a range of frames for outdoor, indoor, and prescription use. The company also provides educational resources about color blindness, a color‑blind test, and a sustainability program. EnChroma operates an online store, retail partnerships, and a support center, and they maintain a blog and media kit for press and community outreach.
image: http://enchroma.com/cdn/shop/files/enchroma_og_image_small_71230167-925c-48b3-ba4d-f6227163eea8.jpg?v=1695073488&width=2048
layout: provider
mcp_servers:
- description: Remote MCP server at enchroma.myshopify.com.
  name: Enchroma MCP Server
  slug: enchroma-mcp-yml
modified: '2026-12-01'
name: Enchroma
nav: Providers
network: true
overview: 'Enchroma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Color Blindness, Eyewear, Accessibility, and Technology.


  Enchroma''s developer surface includes support and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance:
    mcp: platform-generated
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
security:
- kind: domain-security
  name: Enchroma Domain Security
  slug: enchroma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enchroma
tags:
- Company
- Color Blindness
- Eyewear
- Accessibility
- Technology
website: https://enchroma.com
---
