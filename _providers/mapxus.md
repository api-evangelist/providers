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
- description: Indoor positioning and mapping API documented at the developers page.
  name: Mapxus API
  slug: mapxus-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/mapxus/conformance/mapxus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mapxus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mapxus/llms/mapxus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mapxus-llms.txt
- group: other
  href: https://artifacts.apis.io/mapxus/hosts/mapxus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mapxus-hosts.yml
- group: other
  href: https://artifacts.apis.io/mapxus/vendors/mapxus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mapxus-vendors.yml
- group: build
  href: https://artifacts.apis.io/mapxus/packages/mapxus-packages.yml
  title: ''
  type: SDKs
  url: packages/mapxus-packages.yml
- group: build
  href: https://artifacts.apis.io/mapxus/packages/mapxus-packages.yml
  title: ''
  type: Packages
  url: packages/mapxus-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mapxus.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.mapxus.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mapxus
- group: auth
  href: https://artifacts.apis.io/mapxus/security/mapxus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mapxus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mapxus.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.mapxus.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mapxus.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mapxus.com/legal/terms
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.mapxus.com
  - status: 403
    url: https://equityzen.com/company/mapxus
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Mapxus provides an indoor spatial intelligence platform that transforms physical spaces into intelligent, programmable environments for people, robots, and AI. Their solutions enable indoor navigation, mapping, safety, and analytics across venues such as retail, healthcare, education, and transit, supporting multi‑venue management, AI‑driven positioning, and real‑time spatial data.
image: https://cdn.prod.website-files.com/5fcdab37882431044d80df7c/69cb25024084012c4cf3920d_og-img-en.jpg
layout: provider
modified: '2026-12-15'
name: Mapxus
nav: Providers
network: true
overview: 'Mapxus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Indoor, Mapping, Artificial Intelligence, Navigation, and Platform.


  Mapxus'' developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.0
      facet: regulatory
      mean: 15.1
      score: 15.1
      weight: 0.15
    base: 16.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mapxus Domain Security
  slug: mapxus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mapxus
tags:
- Indoor
- Mapping
- Artificial Intelligence
- Navigation
- Platform
website: https://www.mapxus.com
---
