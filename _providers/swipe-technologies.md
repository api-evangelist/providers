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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/swipe-technologies/hosts/swipe-technologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swipe-technologies-hosts.yml
- group: auth
  href: https://artifacts.apis.io/swipe-technologies/security/swipe-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swipe-technologies-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: getswipe.com, the only website on the YC record, answers every path with a Framer 'Site Not Found' 404, and the Float and Accounteer product domains no longer serve the company (float.africa redirects to a gambling site, accounteer.com is a parked lander).
  evidence:
  - status: 404
    url: https://getswipe.com
  - status: 404
    url: https://www.getswipe.com
  - status: 404
    url: https://getswipe.com/robots.txt
  reason: defunct
  state: none
created: '2026-12-23'
description: Swipe Technologies was a London- and Accra-based fintech (Y Combinator Winter 2020) that described itself as building payments, accounting and cashflow management tools for businesses. It operated Float, a B2B payments and cash-flow platform for African businesses, and in 2022 acquired Accounteer, a Nigerian cloud accounting and bookkeeping platform. Press reports describe Float collapsing in 2023; as of 2026-12-24 the company website getswipe.com returns a Framer 'Site Not Found' page, float.africa redirects to an unrelated gambling site and accounteer.com is a parked lander, and no public API, developer documentation or machine-readable contract was found.
layout: provider
modified: '2026-12-24'
name: Swipe Technologies
nav: Providers
network: true
overview: Swipe Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, B2B, and Accounting.
random_paper: 1
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swipe Technologies Domain Security
  slug: swipe-technologies-domain-security
  summary_line: TLSv1.3
slug: swipe-technologies
tags:
- Company
- Fintech
- Payments
- B2B
- Accounting
- Defunct
---
