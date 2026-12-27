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
- group: agent
  href: https://artifacts.apis.io/shipinsystems/well-known/shipinsystems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipinsystems-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipinsystems/hosts/shipinsystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shipinsystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/shipinsystems/vendors/shipinsystems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shipinsystems-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.shipin.ai/solutions/security
- group: auth
  href: https://artifacts.apis.io/shipinsystems/security/shipinsystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipinsystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shipin.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.shipin.ai/blog
- group: start
  title: ''
  type: Login
  url: https://www.shipin.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipin.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipin.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipin/
coverage:
  checked: '2026-12-24'
  detail: ShipIn publishes no developer docs or spec; its only machine surface is an OAuth-protected MCP server at console.shipin.ai/mcp (scopes viz:read/viz:write), advertised by that host's oauth-protected-resource document and answering 401, with no public onboarding path.
  evidence:
  - status: 200
    url: https://console.shipin.ai/.well-known/oauth-protected-resource
  - status: 401
    url: https://console.shipin.ai/mcp
  - status: 404
    url: https://api.shipin.ai/
  - status: 200
    url: https://www.shipin.ai/
  reason: auth-required
  state: gated
created: '2026-12-21'
description: ShipIn (legal entity ShipIn Systems Inc.) is a maritime technology company whose FleetVision platform turns onboard vessel video into real-time, actionable intelligence for ship operators. It provides AI-powered safety and fleet monitoring covering bridge navigation drift, technical failure signals, MARPOL compliance gaps, unsafe crew behavior and vessel security threats, helping fleets prevent incidents, improve operational visibility and strengthen safety culture fleet-wide. No public developer API or documentation was found on its website.
image: https://cdn.prod.website-files.com/698dd9b3eea28fce73f88c97/69c586845cddc45233536975_8b6511d0a1ecab20fdbe0c487b920adb_shipin-homepage-og.png
layout: provider
modified: '2026-12-24'
name: ShipIn
nav: Providers
network: true
overview: 'ShipIn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Shipping, Fleet Management, and Computer Vision.


  ShipIn''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: ShipIn Plans Pricing
  plan_count: 0
  slug: shipinsystems-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShipIn Domain Security
  slug: shipinsystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shipinsystems
tags:
- Company
- Maritime
- Shipping
- Fleet Management
- Computer Vision
- Artificial Intelligence
- Safety
website: https://www.shipin.ai/
---
