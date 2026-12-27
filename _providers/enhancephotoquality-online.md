---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides a photo quality checking and fixing service accessible via the MCP server.
  name: Enhance Photo Quality API
  slug: enhance-photo-quality-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/enhancephotoquality-online/plans/enhancephotoquality-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enhancephotoquality-online-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/enhancephotoquality-online/llms/enhancephotoquality-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enhancephotoquality-online-llms.txt
- group: agent
  href: https://artifacts.apis.io/enhancephotoquality-online/well-known/enhancephotoquality-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enhancephotoquality-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/enhancephotoquality-online/hosts/enhancephotoquality-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enhancephotoquality-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/enhancephotoquality-online/vendors/enhancephotoquality-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enhancephotoquality-online-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enhancephotoquality.online/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://enhancephotoquality.online/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enhancephotoquality.online/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://enhancephotoquality.online/pricing
- group: auth
  href: https://artifacts.apis.io/enhancephotoquality-online/security/enhancephotoquality-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enhancephotoquality-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enhancephotoquality.online
- group: docs
  title: ''
  type: Documentation
  url: https://enhancephotoquality.online/mcp-server
coverage:
  checked: '2026-12-13'
  detail: MCP endpoint requires OAuth 2.1 authentication, returning 401 on initialize.
  evidence:
  - status: 401
    url: https://enhancephotoquality.online/mcp
  reason: auth-required
  state: gated
created: '2026-12-13'
description: Enhance Photo Quality Online offers a free web-based tool that checks and fixes digital photos to meet quality specifications. The service evaluates resolution, sharpness, noise, blockiness, and exposure, then applies a single fix to bring the image up to spec, helping users ensure their photos look professional for any use.
image: https://enhancephotoquality.online/og.jpg
layout: provider
modified: '2026-12-13'
name: Enhance Photo Quality Online
nav: Providers
network: true
overview: 'Enhance Photo Quality Online is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Photos, Image Processing, Web App, and Enhancement.


  Enhance Photo Quality Online''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: Enhance Photo Quality Online Plans Pricing
  plan_count: 9
  slug: enhancephotoquality-online-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.65
  coverage:
    artifact_dirs: 9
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
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enhance Photo Quality Online Domain Security
  slug: enhancephotoquality-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enhancephotoquality-online
tags:
- Photos
- Image Processing
- Web App
- Enhancement
website: https://enhancephotoquality.online
---
