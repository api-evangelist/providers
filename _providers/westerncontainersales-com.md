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
  score: 7.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only public MCP server for Western Container Sales commerce data. Agents can resolve a US ZIP code to a Western Container Sales market, list shipping containers for sale and for rent with pricing
  name: Western Container Sales MCP Server
  slug: western-container-sales-mcp-server
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/westerncontainersales-com/llms/westerncontainersales-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/westerncontainersales-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/westerncontainersales-com/well-known/westerncontainersales-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/westerncontainersales-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/westerncontainersales-com/hosts/westerncontainersales-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/westerncontainersales-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/westerncontainersales-com/vendors/westerncontainersales-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/westerncontainersales-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://buy.westerncontainersales.com/account/login
- group: auth
  href: https://artifacts.apis.io/westerncontainersales-com/security/westerncontainersales-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/westerncontainersales-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://westerncontainersales.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.westerncontainersales.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.westerncontainersales.com/shipping-container-buyers-guide
- group: commercial
  title: ''
  type: Pricing
  url: https://www.westerncontainersales.com/containers
- group: operate
  title: ''
  type: Support
  url: https://www.westerncontainersales.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westerncontainersales.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.westerncontainersales.com/terms
created: '2026-11-28'
description: Western Container Sales provides new and used intermodal shipping containers for purchase or rent across the United States. Customers can browse container sizes, conditions, and pricing, with options for delivery, financing, and a three‑year watertight warranty. The company emphasizes best‑price guarantees, quick 4‑7 day delivery, and support for both commercial and personal storage needs.
layout: provider
mcp_servers:
- description: Remote MCP server at www.westerncontainersales.com; 4 tools listed.
  name: Western Container Sales MCP server
  slug: western-container-sales-mcp-server
modified: '2026-12-07'
name: Western Container Sales
nav: Providers
network: true
overview: 'Western Container Sales is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shipping, Containers, Logistics, Sales, and Rentals.


  Western Container Sales'' developer surface includes documentation, pricing, support, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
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
  name: Western Container Sales Domain Security
  slug: westerncontainersales-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: westerncontainersales-com
tags:
- Shipping
- Containers
- Logistics
- Sales
- Rentals
website: https://westerncontainersales.com/
---
