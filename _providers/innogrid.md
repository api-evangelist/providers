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
  href: https://artifacts.apis.io/innogrid/hosts/innogrid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innogrid-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://innogrid.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://innogrid.com/pr/news
- group: company
  title: ''
  type: Blog
  url: https://innogrid.com/pr/blog
- group: docs
  title: ''
  type: APIReference
  url: https://innogrid.com/contact/reference
- group: auth
  href: https://artifacts.apis.io/innogrid/security/innogrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innogrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://innogrid.com
coverage:
  checked: '2026-12-04'
  detail: Provider's documentation pages are HTML rendered with JavaScript and contain no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://innogrid.com/contact/reference
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Innogrid is a South Korean cloud computing and AI infrastructure specialist offering a full‑stack, customizable cloud platform. The company provides services ranging from IaaS and PaaS to AI‑driven solutions, including proprietary products such as Cloudiverse, Front, and AI Cube. Innogrid focuses on enterprise‑grade performance, security, and integration with modern workloads, serving sectors like finance, manufacturing, and public institutions. Their platform emphasizes flexibility, on‑premise and hybrid deployments, and a strong R&D foundation for continuous innovation.
image: https://www.innogrid.com/og.png
layout: provider
modified: '2026-12-04'
name: Innogrid
nav: Providers
network: true
overview: 'Innogrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Artificial Intelligence, Infrastructure, Platform, and South Korea.


  Innogrid''s developer surface includes engineering blog, API reference, and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innogrid/innogrid-2026-12-08T220639.png
security:
- kind: domain-security
  name: Innogrid Domain Security
  slug: innogrid-domain-security
  summary_line: TLSv1.3 · DMARC
slug: innogrid
tags:
- Cloud
- Artificial Intelligence
- Infrastructure
- Platform
- South Korea
website: https://innogrid.com
---
