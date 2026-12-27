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
- group: agent
  href: https://artifacts.apis.io/herstack-co-uk/llms/herstack-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/herstack-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/herstack-co-uk/hosts/herstack-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/herstack-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/herstack-co-uk/vendors/herstack-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/herstack-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://herstack.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://herstack.co.uk/privacy
- group: auth
  href: https://artifacts.apis.io/herstack-co-uk/security/herstack-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herstack-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://herstack.co.uk/
coverage:
  checked: '2026-11-11'
  detail: No public API documentation or machine‑readable contract was found; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://herstack.co.uk/api
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: Evidence-led editorial guides on perimenopause and women's longevity. Every recommendation cites the research and names a specific Solgar UK supplement that meets our criteria. The site offers a reading room for women navigating hormonal change, with articles on perimenopause, digestion, stress, nutrition, skin, longevity, exercise, meal plans, and journal entries.
image: https://herstack.co.uk/images/og.jpg
layout: provider
modified: '2026-11-11'
name: HerStack
nav: Providers
network: true
overview: HerStack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Women, Perimenopause, Longevity, and Editorial.
random_paper: 17
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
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
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herstack-co-uk/herstack-co-uk-2026-12-08T214449.png
security:
- kind: domain-security
  name: HerStack Domain Security
  slug: herstack-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS
slug: herstack-co-uk
tags:
- Health
- Women
- Perimenopause
- Longevity
- Editorial
website: https://herstack.co.uk/
---
