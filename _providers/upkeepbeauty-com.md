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
- group: other
  href: https://artifacts.apis.io/upkeepbeauty-com/hosts/upkeepbeauty-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upkeepbeauty-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/upkeepbeauty-com/integrations/upkeepbeauty-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upkeepbeauty-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upkeepbeauty-com/vendors/upkeepbeauty-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upkeepbeauty-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/upkeepbeauty-com/security/upkeepbeauty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upkeepbeauty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upkeepbeauty.com/
- group: company
  title: ''
  type: Blog
  url: https://www.upkeepbeauty.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upkeepbeauty.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upkeepbeauty.com/terms-services
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.upkeepbeauty.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upkeepbeauty
coverage:
  checked: '2026-12-24'
  detail: Upkeep is a consumer medspa booking app (iOS/Android) whose Webflow site at www.upkeepbeauty.com links no developer docs, API reference or llms.txt, with provider calendar sync handled through Mindbody, Booker, Boulevard and Square integrations rather than a public API.
  evidence:
  - status: 200
    url: https://www.upkeepbeauty.com/
  - status: 200
    url: https://www.upkeepbeauty.com/how-it-works
  - status: 404
    url: https://www.upkeepbeauty.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Upkeep (Upkeep, Inc.) is a Los Angeles-founded consumer mobile app for discovering, booking and paying for medical aesthetics treatments - injectables, body contouring, facials and lasers, hair removal and restoration, IV and vitamin boosters - at vetted medspa providers near you. Providers join its network to fill empty appointment slots through booking integrations with systems such as Mindbody, Booker, Boulevard and Square, and to reach influencer partners. Upkeep publishes iOS and Android apps but no public developer API. Backed by Anthemis.
image: https://cdn.prod.website-files.com/6310e2237eec865541f5f216/6a0f776f859d6d9622073e2f_ea5bfd13b2f4a8bd3cdce363ccfd16e2_SHARE%20LINK.png
layout: provider
modified: '2026-12-24'
name: Upkeep
nav: Providers
network: true
overview: 'Upkeep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Aesthetics, Med Spa, Booking, and Beauty.


  Upkeep''s developer surface includes engineering blog and 9 more developer resources.'
plans:
- name: Upkeep Plans Pricing
  plan_count: 0
  slug: upkeepbeauty-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Upkeep Rate Limits
  slug: upkeepbeauty-com-rate-limits
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upkeep Domain Security
  slug: upkeepbeauty-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upkeepbeauty-com
tags:
- Company
- Medical Aesthetics
- Med Spa
- Booking
- Beauty
- Mobile App
- Consumer
website: https://www.upkeepbeauty.com/
---
