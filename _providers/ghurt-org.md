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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://ghurt.org/blog/ask-chatgpt-about-garmin-data
- group: agent
  href: https://artifacts.apis.io/ghurt-org/well-known/ghurt-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ghurt-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/ghurt-org/hosts/ghurt-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ghurt-org-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ghurt-org/security/ghurt-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ghurt-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ghurt.org/
- group: docs
  title: ''
  type: Documentation
  url: https://ghurt.org/#documentation
- group: docs
  title: ''
  type: APIReference
  url: https://ghurt.org/#api
- group: start
  title: ''
  type: GettingStarted
  url: https://ghurt.org/#getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:support@ghurt.org
- group: commercial
  title: ''
  type: Pricing
  url: https://ghurt.org/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://ghurt.org/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ghurt.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ghurt.org/privacy
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://ghurt.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: ghurt provides an MCP server that lets you ask AI models like ChatGPT or Claude about your personal health data from devices such as Garmin, Oura, and Whoop. It reads sleep, HRV, recovery, and training load on demand, offering a free tier with no credit card required. The service is designed for easy browser connection and aims to make personal health insights accessible through conversational AI.
image: https://ghurt.org/favicon.svg
layout: provider
modified: '2026-11-10'
name: ghurt
nav: Providers
network: true
overview: 'ghurt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Data, Personal-Analytics, and Free Tier.


  ghurt''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 6 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 15.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ghurt-org/ghurt-org-2026-12-08T212306.png
security:
- kind: domain-security
  name: ghurt Domain Security
  slug: ghurt-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ghurt-org
tags:
- Health
- Artificial Intelligence
- Data
- Personal-Analytics
- Free Tier
- Open Source
website: https://ghurt.org/
---
