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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/goodfoodinstitute/changelog/goodfoodinstitute-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/goodfoodinstitute-changelog.yml
- group: agent
  href: https://artifacts.apis.io/goodfoodinstitute/llms/goodfoodinstitute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodfoodinstitute-llms.txt
- group: agent
  href: https://artifacts.apis.io/goodfoodinstitute/well-known/goodfoodinstitute-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodfoodinstitute-well-known.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gfi.org/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://gfi.org/media/
- group: company
  title: ''
  type: Blog
  url: https://gfi.org/blog/
- group: other
  href: https://artifacts.apis.io/goodfoodinstitute/hosts/goodfoodinstitute-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/goodfoodinstitute-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodfoodinstitute/vendors/goodfoodinstitute-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/goodfoodinstitute-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goodfoodinstitute/security/goodfoodinstitute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodfoodinstitute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gfi.org
coverage:
  checked: '2026-12-18'
  detail: Documentation site reachable but no OpenAPI/AsyncAPI/GraphQL spec found at probed URLs.
  evidence:
  - status: 0
    url: https://api.gfi.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: The Good Food Institute (GFI) is a nonprofit think tank dedicated to improving the global food system for the planet, people, and animals. It focuses on advancing plant‑based and cultivated meat alternatives through research, advocacy, and support for the alternative‑protein industry. GFI provides resources such as scientific research, market data, policy analysis, and a network for innovators, aiming to accelerate the transition to sustainable protein sources.
image: https://gfi.org/wp-content/uploads/2025/09/COM24049_Featured.jpg
layout: provider
modified: '2026-12-02'
name: The Good Food Institute
nav: Providers
network: true
overview: 'The Good Food Institute is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Nutrition, Health, and Startups.


  The Good Food Institute''s developer surface includes changelog, engineering blog, and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 9.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodfoodinstitute/goodfoodinstitute-2026-12-08T212855.png
security:
- kind: domain-security
  name: The Good Food Institute Domain Security
  slug: goodfoodinstitute-domain-security
  summary_line: TLSv1.3 · DMARC
slug: goodfoodinstitute
tags:
- Company
- Food
- Nutrition
- Health
- Startups
website: https://gfi.org
---
