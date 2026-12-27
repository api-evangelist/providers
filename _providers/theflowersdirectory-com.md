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
  score: 8.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/theflowersdirectory-com/llms/theflowersdirectory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theflowersdirectory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theflowersdirectory-com/mcp/theflowersdirectory-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theflowersdirectory-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/theflowersdirectory-com/well-known/theflowersdirectory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theflowersdirectory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theflowersdirectory-com/hosts/theflowersdirectory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theflowersdirectory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theflowersdirectory-com/vendors/theflowersdirectory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theflowersdirectory-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/theflowersdirectory-com/security/theflowersdirectory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theflowersdirectory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theflowersdirectory.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.theflowersdirectory.com/pages/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.theflowersdirectory.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theflowersdirectory.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theflowersdirectory.com/policies/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.theflowersdirectory.com/pages/blogs
created: '2026-11-25'
description: The Flowers Directory is an online floral shop that offers same‑day delivery across thousands of cities. It partners with local florists to provide a wide range of bouquets for occasions such as birthdays, anniversaries, sympathy, and more. The site emphasizes empathy, easy ordering, and a flat delivery fee, aiming to create unexpected delight for loved ones.
image: http://www.theflowersdirectory.com/cdn/shop/files/Screen_Shot_2021-02-13_at_10.05.28_AM_f27f1d65-ea0f-4494-a8e8-b8b9439ea5ad_1200x1200.png?v=1632748248
layout: provider
mcp_servers:
- description: Remote MCP server at www.theflowersdirectory.com.
  name: The Flowers Directory MCP Server
  slug: theflowersdirectory-com-mcp-yml
modified: '2026-11-25'
name: The Flowers Directory
nav: Providers
network: true
overview: 'The Flowers Directory is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Flowers, Same-Day Delivery, Retail, and Gifts.


  The Flowers Directory''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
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
security:
- kind: domain-security
  name: The Flowers Directory Domain Security
  slug: theflowersdirectory-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theflowersdirectory-com
tags:
- E-Commerce
- Flowers
- Same-Day Delivery
- Retail
- Gifts
website: https://theflowersdirectory.com/
---
