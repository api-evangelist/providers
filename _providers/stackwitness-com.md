---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/stackwitness-com/plans/stackwitness-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackwitness-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stackwitness-com/llms/stackwitness-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackwitness-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/stackwitness-com/well-known/stackwitness-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stackwitness-com-security.txt
- group: agent
  href: https://artifacts.apis.io/stackwitness-com/well-known/stackwitness-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackwitness-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackwitness-com/hosts/stackwitness-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackwitness-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackwitness-com/vendors/stackwitness-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackwitness-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stackwitness.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://stackwitness.com/status
- group: auth
  title: ''
  type: Security
  url: https://stackwitness.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stackwitness.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://stackwitness.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://stackwitness.com/blog
- group: auth
  href: https://artifacts.apis.io/stackwitness-com/security/stackwitness-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stackwitness-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stackwitness-com/security/stackwitness-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackwitness-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackwitness.com/
coverage:
  checked: '2026-11-25'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch common OpenAPI URLs returned 404.
  evidence:
  - status: 404
    url: https://api.stackwitness.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: StackWitness provides independent, honest uptime and dependency monitoring. It offers free and paid plans to watch services from multiple regions, delivering public status pages and real-time alerts without requiring sign‑up for basic monitoring. The service emphasizes transparent, consensus‑based health indicators and avoids false‑positive green signals.
image: https://stackwitness.com/og.png
layout: provider
modified: '2026-11-25'
name: StackWitness
nav: Providers
network: true
overview: 'StackWitness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Uptime, Dependency, Status Pages, and Open Source.


  StackWitness'' developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: StackWitness Plans Pricing
  plan_count: 3
  slug: stackwitness-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 20.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StackWitness Domain Security
  slug: stackwitness-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StackWitness Vulnerability Disclosure
  slug: stackwitness-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stackwitness-com
tags:
- Monitoring
- Uptime
- Dependency
- Status Pages
- Open Source
website: https://stackwitness.com/
---
