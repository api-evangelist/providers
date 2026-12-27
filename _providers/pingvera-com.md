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
  href: https://artifacts.apis.io/pingvera-com/llms/pingvera-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pingvera-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pingvera-com/hosts/pingvera-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pingvera-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pingvera-com/security/pingvera-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pingvera-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pingvera.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pingvera.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pingvera.com/privacy.html
- group: company
  title: ''
  type: Blog
  url: https://pingvera.com/blog/
coverage:
  detail: No public API documentation or machine‑readable contract was found for Pingvera.
  evidence:
  - status: 0
    url: https://api.pingvera.com/openapi.json
  - status: 404
    url: https://pingvera.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: Pingvera provides website monitoring and maintenance tools for agencies and developers. It offers uptime checks, form submission monitoring, WordPress health diagnostics, SSL and domain status, and broken‑link detection, all presented in a white‑label dashboard that agencies can brand for their clients. The platform includes pricing plans, a blog with best‑practice guides, and integrates with status pages to keep clients informed of outages.
image: https://pingvera.com/icon-512.png
layout: provider
modified: '2026-11-21'
name: Pingvera
nav: Providers
network: true
overview: 'Pingvera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Software-as-a-Service, Websites, Uptime, and Agency.


  Pingvera''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pingvera Domain Security
  slug: pingvera-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pingvera-com
tags:
- Monitoring
- Software-as-a-Service
- Websites
- Uptime
- Agency
website: https://pingvera.com/
---
