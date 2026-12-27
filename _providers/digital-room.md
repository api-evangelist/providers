---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/digital-room/plans/digital-room-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digital-room-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/digital-room/rate-limits/digital-room-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/digital-room-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/digital-room/security/digital-room-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digital-room-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.digitalroominc.com/
- group: agent
  href: https://artifacts.apis.io/digital-room/llms/digital-room-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digital-room-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitalroominc.com/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: https://www.digitalroominc.com/contact-us.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Packlane
- group: other
  href: https://artifacts.apis.io/digital-room/privacy/digital-room-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digital-room-privacy-policy.yml
coverage:
  checked: '2026-08-13'
  detail: Digital Room manufactures and sells physical print, signage, packaging and apparel through ten consumer storefronts — its software is the checkout, not the product — so there is no /api, /developer or /developers path anywhere on the corporate site, and the one partner channel, the eSigns broker/reseller program, is a checkout discount code that names no API, feed or EDI path.
  evidence:
  - status: 404
    url: https://www.digitalroominc.com/api
  - status: 404
    url: https://www.digitalroominc.com/developers
  - status: 404
    url: https://www.uprinting.com/openapi.json
  - status: 404
    url: https://www.digitalroominc.com/.well-known/agent-card.json
  - status: 200
    url: https://www.uprinting.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: Digital Room is an e-commerce and manufacturing company that for nearly three decades has helped small and medium-sized businesses reach customers, promote products, and build their brands. It sells customized marketing products through ten uniquely branded storefronts — UPrinting, Signs.com, NextDayFlyers, PrintPlace, PrintRunner, eSigns, 48HourPrint, LogoSportswear, Packlane and Packola — backed by purpose-built ordering and design software and a coast-to-coast production network of nine U.S. facilities plus two in the Philippines, covering print, signage, packaging, apparel and promotional products. Sycamore Partners acquired the company from H.I.G. Capital in December 2021; Insight Partners is also an investor, which is how it entered the API Evangelist network. Digital Room publishes no public API, developer portal, OpenAPI definition, MCP server or agent card. Its one machine-readable agent surface is llms.txt — all ten brand storefronts serve a substantive, hand-authored
  file, several with explicit "For AI Agents" routing instructions, while the corporate host serves none.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/digital-room.png
layout: provider
modified: '2026-08-13'
name: Digital Room
nav: Providers
network: true
overview: 'Digital Room is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Printing, Print, and E-Commerce.


  Digital Room''s developer surface includes support and 8 more developer resources.'
plans:
- name: Digital Room Plans Pricing
  plan_count: 0
  slug: digital-room-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Digital Room Rate Limits
  slug: digital-room-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digital-room/digital-room-2026-07-25T212021.png
security:
- kind: domain-security
  name: Digital Room Domain Security
  slug: digital-room-domain-security
  summary_line: TLSv1.3 · DMARC
slug: digital-room
tags:
- Company
- Marketing
- Printing
- Print
- E-Commerce
- Small Business
- Promotional Products
- Packaging
- Signage
- Apparel
- Manufacturing
website: http://www.digitalroominc.com/
---
