---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/semodia/authentication/semodia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/semodia-authentication.yml
- group: agent
  href: https://artifacts.apis.io/semodia/llms/semodia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/semodia-llms.txt
- group: agent
  href: https://artifacts.apis.io/semodia/well-known/semodia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/semodia-well-known.yml
- group: other
  href: https://artifacts.apis.io/semodia/hosts/semodia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/semodia-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://semodia.com/en/legal-notice/
- group: operate
  title: ''
  type: Support
  url: https://support.semodia.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://support.semodia.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://semodia.com/datenschutzerklaerung/
- group: company
  title: ''
  type: Newsroom
  url: https://semodia.com/en/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.semodia.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.mtp.semodia.com/docs/intro
- group: docs
  title: ''
  type: Documentation
  url: https://dev.mtp.semodia.com/
- group: auth
  href: https://artifacts.apis.io/semodia/security/semodia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semodia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://semodia.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://semodia.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Semodia GmbH provides AI‑driven engineering software for modular plant and equipment design. Their platform combines knowledge‑graph data models, modular‑type packages (MTP) and AI tools like Entellia to generate documentation, PLC code and simulation models, targeting manufacturers, integrators and operators.
image: https://semodia.com/_astro/hero-plant-control.ktIotdy0_ZiIjTh.jpg
layout: provider
modified: '2026-12-21'
name: Semodia
nav: Providers
network: true
overview: 'Semodia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Engineering, Modular, Knowledge Graph, and Manufacturing.


  Semodia''s developer surface includes authentication, support, changelog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 20.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Semodia Authentication
  slug: semodia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Semodia Domain Security
  slug: semodia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: semodia
tags:
- Artificial Intelligence
- Engineering
- Modular
- Knowledge Graph
- Manufacturing
website: https://semodia.com
---
