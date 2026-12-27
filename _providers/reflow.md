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
api_count: 1
apis:
- description: ReFlow provides a Redemption Service and NAVswap APIs as documented on their developer portal.
  name: ReFlow API
  slug: reflow-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/reflow/hosts/reflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/reflow/vendors/reflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reflow-vendors.yml
- group: auth
  href: https://artifacts.apis.io/reflow/security/reflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reflow-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.reflow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reflow.com/about-us
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reflow.com/redemption-service
- group: operate
  title: ''
  type: Support
  url: https://www.reflow.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reflow.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reflow.com/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.reflow.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: ReFlow provides services that help open‑end investment funds reduce the adverse impact of investor cash flows on fund returns and shareholder taxes. By offering a Redemption Service and NAVswap, the company enables funds to meet redemptions without sacrificing performance or triggering capital gains, improving tax outcomes for shareholders. Founded in 1997 and backed by a U.S. SEC no‑action letter, Reflow works with participating funds to implement proactive cash‑flow solutions, delivering operational simplicity and cost efficiency while maintaining portfolio confidentiality. backed by basis-set-ventures) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-30'
name: ReFlow Services LLC
nav: Providers
network: true
overview: 'ReFlow Services LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Fund, Tax, and Technology.


  ReFlow Services LLC''s developer surface includes documentation, getting-started guide, support, and 6 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.08
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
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
  name: ReFlow Services LLC Domain Security
  slug: reflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reflow
tags:
- Finance
- Investment
- Fund
- Tax
- Technology
- Services
website: https://www.reflow.com/
---
