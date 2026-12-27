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
  href: https://artifacts.apis.io/magnaplay/llms/magnaplay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magnaplay-llms.txt
- group: other
  href: https://artifacts.apis.io/magnaplay/hosts/magnaplay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/magnaplay-hosts.yml
- group: auth
  href: https://artifacts.apis.io/magnaplay/security/magnaplay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magnaplay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magnaplay.com
coverage:
  checked: '2026-12-23'
  detail: magnaplay.com serves only a JavaScript redirect to /lander, which forwards to a GoDaddy domain-for-sale page, api.magnaplay.com does not resolve and the MagnaPlay GitHub org has no public repos, so no API contract or developer surface exists for this inactive YC W23 localization startup.
  evidence:
  - note: 114-byte JS redirect to /lander
    status: 200
    url: https://magnaplay.com/
  - note: redirects to forsale.godaddy.com/forsale/magnaplay.com (parked domain)
    status: 403
    url: https://magnaplay.com/lander
  - note: same 114-byte /lander redirect shell, not a spec
    status: 200
    url: https://magnaplay.com/openapi.json
  reason: defunct
  state: none
created: '2026-12-23'
description: 'MagnaPlay was a Y Combinator Winter 2023 startup building AI-powered game translation and localization software: a SaaS platform combining machine translation, expert human translators and workflow tooling so game developers could localize titles without sourcing freelancers. Its YC listing names the founders as former founders, and its domain magnaplay.com now serves a GoDaddy domain-for-sale parking page; no public API, developer portal or documentation was found.'
layout: provider
modified: '2026-12-23'
name: MagnaPlay
nav: Providers
network: true
overview: MagnaPlay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Localization, Translation, and Artificial Intelligence.
random_paper: 34
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MagnaPlay Domain Security
  slug: magnaplay-domain-security
  summary_line: TLSv1.3
slug: magnaplay
tags:
- Company
- Gaming
- Localization
- Translation
- Artificial Intelligence
- Y Combinator
website: https://magnaplay.com
---
