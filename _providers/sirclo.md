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
- description: Sirclo provides e‑commerce solutions but no public machine‑readable API contract was found.
  name: Sirclo API
  slug: sirclo-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/sirclo/hosts/sirclo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sirclo-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sirclo.com/press
- group: auth
  href: https://artifacts.apis.io/sirclo/security/sirclo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sirclo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sirclo.com
- group: operate
  title: ''
  type: Support
  url: https://sirclo.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sirclo.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sirclo.com/terms-of-use
coverage:
  checked: '2026-12-21'
  detail: The provider’s documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec could be located.
  evidence:
  - status: 200
    url: https://sirclo.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sirclo is an Indonesian omnichannel commerce enabler founded in 2013. It provides end‑to‑end e‑commerce solutions, marketplace integration, AI‑powered analytics and fulfillment services for enterprise brands, helping them scale across online sales channels and digital experiences.
image: https://framerusercontent.com/images/8K0SpjuAIK8pcq3qHK1ZnmWO0M.webp
layout: provider
modified: '2026-12-21'
name: Sirclo
nav: Providers
network: true
overview: 'Sirclo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Omnichannel Commerce, E‑commerce Enablement, Live Commerce, Analytics, and Fulfilment.


  Sirclo''s developer surface includes support and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sirclo Domain Security
  slug: sirclo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sirclo
tags:
- Omnichannel Commerce
- E‑commerce Enablement
- Live Commerce
- Analytics
- Fulfilment
website: https://sirclo.com
---
