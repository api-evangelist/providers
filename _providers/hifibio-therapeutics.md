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
- description: HiFiBiO Therapeutics provides a developer portal for its DIS platform, but no public machine‑readable API contract was found.
  name: HiFiBiO Therapeutics API
  slug: hifibio-therapeutics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/hifibio-therapeutics/hosts/hifibio-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hifibio-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/hifibio-therapeutics/vendors/hifibio-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hifibio-therapeutics-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hifibio.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://hifibio.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://hifibio.com/about/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hifibio
- group: auth
  href: https://artifacts.apis.io/hifibio-therapeutics/security/hifibio-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hifibio-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hifibio.com
coverage:
  checked: '2026-12-03'
  detail: Public website provides no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications despite a developer portal link.
  evidence:
  - status: 404
    url: https://hifibio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HiFiBiO Therapeutics is a clinical‑stage biotechnology company that develops curative immunotherapies using its proprietary Drug Intelligence Science (DIS®) platform, which combines single‑cell technology with AI/ML analytics. The company applies this platform to target discovery, antibody selection, and predictive biomarker identification for autoimmune diseases and cancer, and partners with pharmaceutical firms to advance its pipeline.
image: https://hifibio.com/wp-content/themes/hifibio/screenshot.png
layout: provider
modified: '2026-12-03'
name: HiFiBiO Therapeutics
nav: Providers
network: true
overview: HiFiBiO Therapeutics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Drug Intelligence Science, Single‑cell technology, AI/ML analytics, and Clinical Stage.
random_paper: 32
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hifibio-therapeutics/hifibio-therapeutics-2026-12-08T214605.png
security:
- kind: domain-security
  name: HiFiBiO Therapeutics Domain Security
  slug: hifibio-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hifibio-therapeutics
tags:
- Biotechnology
- Drug Intelligence Science
- Single‑cell technology
- AI/ML analytics
- Clinical Stage
- Partnerships
website: https://hifibio.com
---
