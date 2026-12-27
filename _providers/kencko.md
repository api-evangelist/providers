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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kencko API (no OpenAPI spec discovered)
  name: kencko
  slug: kencko
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kencko/llms/kencko-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kencko-llms.txt
- group: agent
  href: https://artifacts.apis.io/kencko/well-known/kencko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kencko-well-known.yml
- group: other
  href: https://artifacts.apis.io/kencko/hosts/kencko-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kencko-hosts.yml
- group: other
  href: https://artifacts.apis.io/kencko/vendors/kencko-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kencko-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kencko.com/pages/terms
- group: start
  title: ''
  type: Login
  url: https://www.kencko.com/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kencko
- group: auth
  href: https://artifacts.apis.io/kencko/security/kencko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kencko-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kencko.com
coverage:
  checked: '2026-12-05'
  detail: No machine‑readable API contract (OpenAPI/GraphQL) could be retrieved; the API reference page returns 404.
  evidence:
  - status: 404
    url: https://www.kencko.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Kencko is a direct‑to‑consumer food brand offering freeze‑dried fruit and vegetable smoothie packs that can be quickly reconstituted at home. Founded in 2019, the company focuses on making healthy, plant‑rich diets accessible, emphasizing sustainability and convenience. Their products are sold online and in stores, with a subscription model and partnerships with retailers like Walmart.
layout: provider
modified: '2026-12-04'
name: Kencko
nav: Providers
network: true
overview: Kencko is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Health, Subscription, and Sustainability.
random_paper: 35
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 10.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kencko/kencko-2026-12-08T222617.png
security:
- kind: domain-security
  name: Kencko Domain Security
  slug: kencko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kencko
tags:
- Company
- Food
- Health
- Subscription
- Sustainability
website: https://www.kencko.com
---
