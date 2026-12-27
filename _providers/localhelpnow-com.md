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
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/localhelpnow-com/llms/localhelpnow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localhelpnow-com-llms.txt
- group: other
  href: https://artifacts.apis.io/localhelpnow-com/a2a/localhelpnow-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/localhelpnow-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/localhelpnow-com/hosts/localhelpnow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/localhelpnow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/localhelpnow-com/vendors/localhelpnow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/localhelpnow-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localhelpnow.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localhelpnow.com/privacy
- group: auth
  href: https://artifacts.apis.io/localhelpnow-com/security/localhelpnow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localhelpnow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localhelpnow.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://localhelpnow.com/api/mcp
  - status: 200
    url: https://localhelpnow.com/
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: LocalHelpNow connects homeowners with a single licensed, insured local professional who answers calls and shows up promptly, eliminating the hassle of dealing with multiple strangers. The service verifies state licenses, ensures insurance coverage, and offers a straightforward “one pro” experience for home repairs and maintenance, focusing on reliability, professionalism, and quick response.
layout: provider
modified: '2026-11-17'
name: LocalHelpNow
nav: Providers
network: true
overview: LocalHelpNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Services, Home Repair, Licensed Professionals, On-Demand, and Local.
random_paper: 12
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 7.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/localhelpnow-com/localhelpnow-com-2026-12-08T225115.png
security:
- kind: domain-security
  name: LocalHelpNow Domain Security
  slug: localhelpnow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: localhelpnow-com
tags:
- Home Services
- Home Repair
- Licensed Professionals
- On-Demand
- Local
website: https://localhelpnow.com/
---
