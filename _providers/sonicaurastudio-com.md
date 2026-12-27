---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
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
- description: Model Context Protocol (MCP) API for Sonicaura Studio enabling audio processing tools integration.
  name: Sonicaura MCP
  slug: sonicaura-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sonicaurastudio-com/plans/sonicaurastudio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonicaurastudio-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sonicaurastudio-com/well-known/sonicaurastudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sonicaurastudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sonicaurastudio-com/hosts/sonicaurastudio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sonicaurastudio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonicaurastudio-com/vendors/sonicaurastudio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sonicaurastudio-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sonicaurastudio-com/security/sonicaurastudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonicaurastudio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sonicaurastudio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sonicaurastudio.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://www.sonicaurastudio.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sonicaurastudio.com/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.sonicaurastudio.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonicaurastudio.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonicaurastudio.com/terms
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the API host.
  evidence:
  - status: 404
    url: https://api.sonicaurastudio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Sonicaura Studio provides an AI-powered audio production workspace and Model Context Protocol (MCP) server for creators and developers. Users can clean, separate, and enhance vocals, instruments, and full mixes directly in the browser, with tools for chord recognition, MIDI extraction, background music generation, and more. The platform offers credit‑based usage, a pricing page, and extensive documentation for integrating its MCP into AI agents.
image: https://www.sonicaurastudio.com/opengraph-image?b2f287235a9b80d5
layout: provider
modified: '2026-11-25'
name: Sonicaura Studio
nav: Providers
network: true
overview: 'Sonicaura Studio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Audio, Creative, MCP, and Studio.


  Sonicaura Studio''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Sonicaura Studio Plans Pricing
  plan_count: 4
  slug: sonicaurastudio-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 20.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sonicaura Studio Domain Security
  slug: sonicaurastudio-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sonicaurastudio-com
tags:
- Artificial Intelligence
- Audio
- Creative
- MCP
- Studio
- Web App
website: https://sonicaurastudio.com/
---
