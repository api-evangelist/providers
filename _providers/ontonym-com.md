---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ontonym API providing access to graph data and management
  name: Ontonym API
  slug: ontonym-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/ontonym-com/security/ontonym-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ontonym-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ontonym-com/authentication/ontonym-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ontonym-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ontonym-com/well-known/ontonym-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ontonym-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ontonym-com/hosts/ontonym-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ontonym-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ontonym
- group: auth
  href: https://artifacts.apis.io/ontonym-com/security/ontonym-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ontonym-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ontonym-com/security/ontonym-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontonym-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ontonym.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ontonym.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.ontonym.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ontonym.com/how-it-works
- group: company
  title: ''
  type: Blog
  url: https://www.ontonym.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ontonym.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ontonym.com/terms
created: '2026-11-19'
description: Ontonym provides a platform that records and surfaces a firm’s decision history, aggregating meeting transcripts, memos, and deal documents into searchable, AI‑driven graphs. Users can query past decisions, view supporting evidence, and ensure institutional memory across teams. The service emphasizes privacy, security, and compliance, operating under Datapare Ltd in the UK.
layout: provider
modified: '2026-11-19'
name: Ontonym
nav: Providers
network: true
overview: 'Ontonym is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Ontonym''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 19.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.84
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 41.9
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ontonym Authentication
  slug: ontonym-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ontonym Domain Security
  slug: ontonym-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ontonym Vulnerability Disclosure
  slug: ontonym-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: ontonym-com
tags:
- Company
website: https://www.ontonym.com/
---
