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
  href: https://artifacts.apis.io/triller/llms/triller-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triller-llms.txt
- group: other
  href: https://artifacts.apis.io/triller/hosts/triller-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/triller-hosts.yml
- group: auth
  href: https://artifacts.apis.io/triller/security/triller-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triller-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triller.co
coverage:
  detail: The recorded Website triller.co serves a GoDaddy parking lander (script redirect to /lander, then forsale.godaddy.com/forsale/triller.co), and trillergroup.com serves the same lander. triller.com 301-redirects to trillercommunication.com, a different host and not verified as this company. Press coverage (2026) reports the legacy Triller app was shut down and Triller Group Inc. rebranded as Eight Holdings Inc. Adopting a rebrand domain is an identity decision, so name, description and Website are left unchanged for human review.
  evidence:
  - status: 200
    url: https://triller.co
  - status: 403
    url: https://forsale.godaddy.com/forsale/triller.co
  - status: 200
    url: https://www.trillergroup.com
  - status: 301
    url: https://triller.com
  - status: 200
    url: https://briefglance.com/companies/triller-group-inc-triller-app-agba-bare-knuckle-fighting-championship-bkfc-trillertv/pulses/50953
  reason: defunct
  state: none
created: '2026-12-23'
description: 'Triller is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-23'
name: Triller
nav: Providers
network: true
overview: Triller is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 6
score:
  band: minimal
  composite: 1.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Triller Domain Security
  slug: triller-domain-security
  summary_line: TLSv1.3
slug: triller
tags:
- Company
website: https://triller.co
---
