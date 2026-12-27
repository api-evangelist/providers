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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goldengate.org/bus/terms-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://www.goldengate.org/district/doing-business/register-as-a-vendor/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goldengate.org/privacy-policies/
- group: company
  title: ''
  type: Newsroom
  url: https://www.goldengate.org/news/article/
- group: other
  title: ''
  type: Leadership
  url: https://www.goldengate.org/district/about-the-district/leadership/
- group: other
  href: https://artifacts.apis.io/goldengateferry/hosts/goldengateferry-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/goldengateferry-hosts.yml
- group: auth
  href: https://artifacts.apis.io/goldengateferry/security/goldengateferry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goldengateferry-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goldengate.org/ferry/
coverage:
  checked: '2026-12-18'
  detail: No public API specifications or documentation were found for Goldengateferry; the provider appears to be a transportation service without a software API.
  evidence:
  - status: 0
    url: https://api.goldengate.org/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Goldengateferry appears in the API Evangelist secondary-market harvest as a stub entry with minimal publicly available information. No official website, documentation, or detailed corporate description could be located through standard web searches and direct URL attempts. The company is listed on equityzen.com as a placeholder entry, but no further details about its services, products, or operational scope are verifiable at this time.
layout: provider
modified: '2026-12-02'
name: Golden Gate Ferry
nav: Providers
network: true
overview: 'Golden Gate Ferry is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ferry, Transportation, Data, and Public Transportation.


  Golden Gate Ferry''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goldengateferry/goldengateferry-2026-12-08T212801.png
security:
- kind: domain-security
  name: Golden Gate Ferry Domain Security
  slug: goldengateferry-domain-security
  summary_line: TLSv1.2 · DMARC
slug: goldengateferry
tags:
- Company
- Ferry
- Transportation
- Data
- Public Transportation
- Schedule
- Fares
website: https://www.goldengate.org/ferry/
---
