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
  href: https://artifacts.apis.io/townbrief-com/llms/townbrief-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/townbrief-com-llms.txt
- group: other
  href: https://artifacts.apis.io/townbrief-com/hosts/townbrief-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/townbrief-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://townbrief.com/login
- group: auth
  href: https://artifacts.apis.io/townbrief-com/security/townbrief-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/townbrief-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://townbrief.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://townbrief.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://townbrief.com/terms
- group: start
  title: ''
  type: DeveloperPortal
  url: https://townbrief.com/desk
- group: commercial
  title: ''
  type: Pricing
  url: https://townbrief.com/advertise
coverage:
  checked: '2026-11-27'
  detail: API reference page https://www.townbrief.com/api returns 404, showing no public machine‑readable spec.
  evidence:
  - status: 404
    url: https://www.townbrief.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Townbrief provides local government news and data, aggregating meeting recordings, agendas, and minutes from towns across multiple states. It offers a free Morning Brief, research alerts, and tools for newsrooms and organizations to stay informed about municipal decisions. The platform covers towns in Massachusetts, Connecticut, New Hampshire, New Jersey, New York, and Pennsylvania, delivering timely updates and searchable archives.
image: https://www.townbrief.com/brand/card/wayland.png
layout: provider
modified: '2026-11-26'
name: Townbrief
nav: Providers
network: true
overview: 'Townbrief is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, News, Local Government, and Data Aggregation.


  Townbrief''s developer surface includes pricing and 8 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Townbrief Domain Security
  slug: townbrief-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: townbrief-com
tags:
- Company
- News
- Local Government
- Data Aggregation
website: https://townbrief.com/
---
