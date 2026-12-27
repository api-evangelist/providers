---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 1
apis:
- description: Reelhouse offers a public API for creating listing videos, described in the Guides documentation.
  name: Reelhouse API
  slug: reelhouse-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/reelhouse-io/plans/reelhouse-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reelhouse-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reelhouse-io/well-known/reelhouse-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reelhouse-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/reelhouse-io/hosts/reelhouse-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reelhouse-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/reelhouse-io/vendors/reelhouse-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reelhouse-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reelhouse-io/security/reelhouse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reelhouse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reelhouse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://reelhouse.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://reelhouse.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reelhouse.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reelhouse.io/terms
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC specifications were found despite probing documented hosts.
  evidence:
  - status: 200
    url: https://reelhouse.io/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Reelhouse provides free listing videos for real estate agents, allowing them to create vertical video tours from property photos and details in minutes. The service, offered by Intuzu LLC, reads listing links, extracts address, price, and images, then generates share‑ready videos for platforms like TikTok, Instagram Reels, Facebook and Shorts. Users can customize captions, music, and branding, and download the final video without needing an account or credit card. Reelhouse aims to simplify real‑estate marketing by turning static listings into engaging short‑form video content.
image: https://reelhouse.io/og.png
layout: provider
modified: '2026-11-22'
name: Reelhouse
nav: Providers
network: true
overview: 'Reelhouse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Video Marketing, Software-as-a-Service, and Intuzu.


  Reelhouse''s developer surface includes documentation, pricing, and 8 more developer resources.'
plans:
- name: Reelhouse Plans Pricing
  plan_count: 4
  slug: reelhouse-io-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.92
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reelhouse Domain Security
  slug: reelhouse-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reelhouse-io
tags:
- Real Estate
- Video Marketing
- Software-as-a-Service
- Intuzu
website: https://reelhouse.io/
---
