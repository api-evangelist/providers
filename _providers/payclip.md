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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Payclip API (no public documentation found)
  name: Payclip API
  slug: payclip-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/payclip/well-known/payclip-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/payclip-api-security.txt
- group: agent
  href: https://artifacts.apis.io/payclip/well-known/payclip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/payclip-well-known.yml
- group: other
  href: https://artifacts.apis.io/payclip/hosts/payclip-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/payclip-hosts.yml
- group: other
  href: https://artifacts.apis.io/payclip/vendors/payclip-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/payclip-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payclip.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://payclip.com/media/faqs
- group: other
  title: ''
  type: Leadership
  url: https://payclip.com/team/juan-franck
- group: company
  title: ''
  type: Blog
  url: https://payclip.com/media/blog
- group: auth
  href: https://artifacts.apis.io/payclip/security/payclip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payclip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payclip.com
coverage:
  checked: '2026-12-19'
  detail: OpenAPI spec endpoints returned 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.payclip.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-18'
description: Clip, operating as Payclip, is a leading digital payments and commerce enablement platform in Mexico. Founded in 2012, it helps small and medium-sized merchants digitize financial operations, offering payment processing, financial services, and software solutions that reduce friction and increase efficiency for businesses across the region.
image: https://cdn.prod.website-files.com/635aa55e76b13b5f73be2fe0/64627a7976292b7af3adc01a_Facebook-linkedin-slack.webp
layout: provider
modified: '2026-12-18'
name: Payclip
nav: Providers
network: true
overview: 'Payclip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Commerce, Fintech, and Mexico.


  Payclip''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 19.5
      score: 11.5
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.34
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Payclip Domain Security
  slug: payclip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payclip
tags:
- Company
- Payments
- Commerce
- Fintech
- Mexico
website: https://payclip.com
---
