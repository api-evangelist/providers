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
- description: OneWaySMS provides SMS messaging services; the API is documented on their website but no machine‑readable contract was found.
  name: OneWaySMS API
  slug: onewaysms-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/onewaysms/plans/onewaysms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onewaysms-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/onewaysms/hosts/onewaysms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onewaysms-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onewaysms.com.my/terms.htm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onewaysms.com.my/privacy.htm
- group: commercial
  title: ''
  type: Pricing
  url: https://onewaysms.com.my/pricing.htm
- group: company
  title: ''
  type: Blog
  url: https://onewaysms.com.my/blog/
- group: auth
  href: https://artifacts.apis.io/onewaysms/security/onewaysms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onewaysms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onewaysms.com.my/
coverage:
  checked: '2026-11-16'
  detail: The provider's website lists pricing and API reference but no OpenAPI/AsyncAPI/GraphQL spec is publicly available.
  evidence:
  - status: 200
    url: https://onewaysms.com.my/pricing.htm
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: One Way SMS Malaysia is a mobile communication provider focusing on efficient business SMS solutions for corporate clients across Australasia and Asia. Over 9 years in operation, they offer bulk SMS, WhatsApp, picture and interactive messaging with no setup fees, contracts, or hardware requirements. Their platform supports multiple countries, provides fast delivery, and includes a free trial and money‑back guarantee.
layout: provider
modified: '2026-11-15'
name: OneWaySMS
nav: Providers
network: true
overview: 'OneWaySMS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Marketing, Communications, and Malaysia.


  OneWaySMS''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
plans:
- name: OneWaySMS Plans Pricing
  plan_count: 9
  slug: onewaysms-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.96
      facet: regulatory
      mean: 20.4
      score: 7.3
      weight: 0.15
    base: 15.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneWaySMS Domain Security
  slug: onewaysms-domain-security
  summary_line: TLSv1.2
slug: onewaysms
tags:
- SMS
- Marketing
- Communications
- Malaysia
website: https://onewaysms.com.my/
---
