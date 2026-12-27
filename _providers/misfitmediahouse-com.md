---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'ChangePacket (also called DeltaFeed) is a low-token change-memory service for public webpages and MCP tool surfaces, advertised by Misfit Mediahouse in its machine-readable product feed with a hosted '
  name: ChangePacket API
  slug: changepacket
- description: 'Misfit Machine Agent is a public A2A agent registered by Misfit Mediahouse in the A2A Registry for machine-facing security and readiness diagnostics: scrubbing a public business website, auditing a Sh'
  name: Misfit Machine Agent (A2A)
  slug: misfit-machine-agent
- description: 'Misfit Machine Store is the Universal Commerce Protocol shopping service Misfit Mediahouse declares in its /.well-known/ucp business profile: a REST transport and an MCP transport implementing the dev'
  name: Misfit Machine Store (UCP)
  slug: misfit-machine-store
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/misfitmediahouse-com/conformance/misfitmediahouse-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/misfitmediahouse-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/misfitmediahouse-com/rate-limits/misfitmediahouse-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/misfitmediahouse-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/misfitmediahouse-com/plans/misfitmediahouse-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/misfitmediahouse-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/misfitmediahouse-com/llms/misfitmediahouse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/misfitmediahouse-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/misfitmediahouse-com/well-known/misfitmediahouse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/misfitmediahouse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/misfitmediahouse-com/hosts/misfitmediahouse-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/misfitmediahouse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/misfitmediahouse-com/vendors/misfitmediahouse-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/misfitmediahouse-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/misfitmediahouse-com/security/misfitmediahouse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misfitmediahouse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://misfitmediahouse.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://misfitmediahouse.com/products
- group: operate
  title: ''
  type: Support
  url: https://misfitmediahouse.com/operator
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MisfitMEdiAhouse
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/misfit-mediahouse-undefined-31a235431
- group: other
  title: ''
  type: X
  url: https://x.com/misfitmediahous
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/misfit_mediahouse/
created: '2026-12-23'
description: 'Misfit Mediahouse is a Utah-based web and AI agency that builds business websites, booking and payment flows, AI receptionists, lead follow-up, ecommerce and custom software, and sells its own products: a free Shopify store and business health scanner, the QuoteLink one-page lead site, the Misfit AI V2 lead engine, the Auto Edge dealership demo, and ChangePacket, a low-token change-memory service for public webpages and MCP tool surfaces offered as a hosted API and MCP interface. Its machine surfaces (ChangePacket and the Misfit Machine A2A agent) run on Supabase Edge Functions; on 2026-12-23 those endpoints answered HTTP 402 because the hosting project was restricted for exceeding its database quota.'
layout: provider
mcp_servers:
- description: Remote MCP server at cibcxqrqiqvzpardbdrw.supabase.co.
  name: ChangePacket MCP
  slug: changepacket-mcp
modified: '2026-12-23'
name: Misfit Mediahouse
nav: Providers
network: true
overview: 'Misfit Mediahouse is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including ChangePacket API, and 2 more. Tagged areas include Company, Agency, Artificial Intelligence, Web Development, and E-Commerce.


  Misfit Mediahouse''s developer surface includes pricing, support, and 13 more developer resources.'
plans:
- name: Misfit Mediahouse Plans Pricing
  plan_count: 4
  slug: misfitmediahouse-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Misfit Mediahouse Rate Limits
  slug: misfitmediahouse-com-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 27.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 58.0
    catalog_earned_first_party: 20.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 14.0
    discoverability: 76.7
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Misfit Mediahouse Domain Security
  slug: misfitmediahouse-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: misfitmediahouse-com
tags:
- Company
- Agency
- Artificial Intelligence
- Web Development
- E-Commerce
- Shopify
- MCP
- Agents
- Lead Generation
website: https://misfitmediahouse.com/
---
