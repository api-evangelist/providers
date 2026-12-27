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
- group: auth
  href: https://artifacts.apis.io/unifly-aero/well-known/unifly-aero-ext-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unifly-aero-ext-security.txt
- group: agent
  href: https://artifacts.apis.io/unifly-aero/well-known/unifly-aero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unifly-aero-well-known.yml
- group: other
  href: https://artifacts.apis.io/unifly-aero/hosts/unifly-aero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unifly-aero-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unifly.aero/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unifly.aero/index.php/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.unifly.aero/
- group: auth
  href: https://artifacts.apis.io/unifly-aero/security/unifly-aero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unifly-aero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unifly.aero/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.unifly.aero/
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: Unifly, an aviation technology company, enhances autonomous aviation safety and efficiency by digitizing traffic management and integrating with UAS and Urban Air Mobility (UAM). Their proven UTM solutions are deployed worldwide in over ten countries, addressing the surge in air traffic and supporting operators, ANSPs, ports, and defence organisations.
layout: provider
modified: '2026-11-09'
name: Unifly
nav: Providers
network: true
overview: 'Unifly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Drone, UTM, and Air Traffic Management.


  Unifly''s developer surface includes documentation and 7 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unifly Domain Security
  slug: unifly-aero-domain-security
  summary_line: TLSv1.3
slug: unifly-aero
tags:
- Company
- Aviation
- Drone
- UTM
- Air Traffic Management
- Autonomous
website: https://www.unifly.aero/
---
