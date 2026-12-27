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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://www.naio-technologies.com/en/cvd
- group: agent
  href: https://artifacts.apis.io/naiotechnologies/llms/naiotechnologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naiotechnologies-llms.txt
- group: auth
  href: https://artifacts.apis.io/naiotechnologies/well-known/naiotechnologies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/naiotechnologies-security.txt
- group: agent
  href: https://artifacts.apis.io/naiotechnologies/well-known/naiotechnologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naiotechnologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/naiotechnologies/hosts/naiotechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naiotechnologies-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naio-technologies.com/mentions-legales/
- group: company
  title: ''
  type: Newsroom
  url: https://www.naio-technologies.com/en/press/
- group: auth
  href: https://artifacts.apis.io/naiotechnologies/security/naiotechnologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/naiotechnologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/naiotechnologies/security/naiotechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naiotechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.naio-technologies.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.naio-technologies.com
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Naïo Technologies designs and manufactures fully electric, autonomous agricultural robots that help farmers increase profitability, reduce labor strain, and promote sustainable practices. For nearly 15 years the French company has developed versatile robots such as OZ, TED, JO, ORIO and SANKA for vineyards, nurseries, vegetable farms and specialty crops, offering tools for sowing, weeding, pruning and soil preparation across five continents.
layout: provider
modified: '2026-12-16'
name: Naiotechnologies
nav: Providers
network: true
overview: Naiotechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Robotics, Autonomous, and Sustainability.
random_paper: 27
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 9.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Naiotechnologies Domain Security
  slug: naiotechnologies-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Naiotechnologies Vulnerability Disclosure
  slug: naiotechnologies-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: naiotechnologies
tags:
- Company
- Agriculture
- Robotics
- Autonomous
- Sustainability
- French
website: https://www.naio-technologies.com
---
