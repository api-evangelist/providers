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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ad-army/plans/ad-army-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ad-army-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ad-army/well-known/ad-army-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ad-army-well-known.yml
- group: other
  href: https://artifacts.apis.io/ad-army/hosts/ad-army-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ad-army-hosts.yml
- group: other
  href: https://artifacts.apis.io/ad-army/vendors/ad-army-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ad-army-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ad-army/security/ad-army-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ad-army-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ad.army/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ad.army/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://ad.army/pricing
- group: operate
  title: ''
  type: Support
  url: https://ad.army/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ad.army/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ad.army/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.ad.army/api/mcp
  - status: 200
    url: https://ad.army/
  reason: partner-login
  state: gated
created: '2026-12-06'
description: Ad Army provides an AI‑powered creative studio and playground that lets marketers generate images, videos and audio ads from product photos. Users can start for free, explore variations, and scale with credit‑based plans for creators and teams. The platform offers a studio workflow, MCP integration, and pricing tiers ranging from a free starter credit package to enterprise plans, all accessible via a web‑based interface.
image: https://ad.army/assets/showcase/campaign-en.mp4
layout: provider
modified: '2026-12-06'
name: Ad Army
nav: Providers
network: true
overview: 'Ad Army is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Advertising, Creative, and Marketing.


  Ad Army''s developer surface includes pricing, support, and 9 more developer resources.'
plans:
- name: Ad Army Plans Pricing
  plan_count: 7
  slug: ad-army-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ad-army/ad-army-2026-12-08T090946.png
security:
- kind: domain-security
  name: Ad Army Domain Security
  slug: ad-army-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ad-army
tags:
- Company
- Artificial Intelligence
- Advertising
- Creative
- Marketing
website: https://ad.army/
---
