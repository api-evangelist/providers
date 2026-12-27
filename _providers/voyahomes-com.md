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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/voyahomes-com/llms/voyahomes-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyahomes-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/voyahomes-com/well-known/voyahomes-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voyahomes-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/voyahomes-com/hosts/voyahomes-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voyahomes-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/voyahomes-com/vendors/voyahomes-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voyahomes-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voyahomes-com/security/voyahomes-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyahomes-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voyahomes.com/
- group: docs
  title: ''
  type: Documentation
  url: https://voyahomes.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://voyahomes.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://voyahomes.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://voyahomes.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voyahomes.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voyahomes.com/terms
- group: agent
  title: ''
  type: llms
  url: https://voyahomes.com/llms.txt
coverage:
  checked: '2026-11-28'
  detail: OpenAPI spec endpoints on api.voyahomes.com returned HTTP 525 errors, and no machine‑readable documentation was found.
  evidence:
  - status: 525
    url: https://api.voyahomes.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Voya Homes is a multi-country vacation‑rental marketplace offering destination‑aware search, regional maps, and nearby services across the Americas. The platform supports reservations in Portuguese, English, and Spanish, providing a contact email for reservations and general support. It includes clear privacy and terms pages, pricing information, and an AI assistant guide, reflecting a comprehensive travel accommodation service.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/Sl5LXAWC7zdaVN88ilqCUMXsruX2/social-images/social-1775232912837-361.webp
layout: provider
modified: '2026-11-28'
name: Voya Homes
nav: Providers
network: true
overview: 'Voya Homes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vacation Rentals, Travel, Marketplace, Multi-Country, and Hospitality.


  Voya Homes'' developer surface includes documentation, API reference, getting-started guide, support, and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Voya Homes Domain Security
  slug: voyahomes-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voyahomes-com
tags:
- Vacation Rentals
- Travel
- Marketplace
- Multi-Country
- Hospitality
website: https://voyahomes.com/
---
