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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://jakehandy.com/for-agents
- group: agent
  href: https://artifacts.apis.io/jakehandy-com/llms/jakehandy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jakehandy-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jakehandy-com/a2a/jakehandy-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jakehandy-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/jakehandy-com/well-known/jakehandy-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jakehandy-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jakehandy-com/well-known/jakehandy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jakehandy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jakehandy-com/hosts/jakehandy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jakehandy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jakehandy-com/vendors/jakehandy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jakehandy-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jakehandy
- group: auth
  href: https://artifacts.apis.io/jakehandy-com/security/jakehandy-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jakehandy-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jakehandy-com/security/jakehandy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jakehandy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jakehandy.com/
coverage:
  checked: '2026-11-13'
  detail: The provider's site returns a 404 for the documented API reference page, offering no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract.
  evidence:
  - status: 404
    url: https://jakehandy.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jake Handy is an AI product manager and newsletter author based in Nashville, Tennessee. He works at The MLC focusing on automation and writes the Handy AI newsletter, covering AI industry trends, music model mapping, and personal projects. His site showcases his professional background, AI insights, and various side projects, providing a hub for his work and thought leadership.
image: https://jakehandy.com/public/og/home.png
layout: provider
modified: '2026-11-12'
name: Jake Handy
nav: Providers
network: true
overview: Jake Handy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Product Management, Newsletters, Nashville, and Automation.
random_paper: 27
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jakehandy-com/jakehandy-com-2026-12-08T221540.png
security:
- kind: domain-security
  name: Jake Handy Domain Security
  slug: jakehandy-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Jake Handy Vulnerability Disclosure
  slug: jakehandy-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jakehandy-com
tags:
- Artificial Intelligence
- Product Management
- Newsletters
- Nashville
- Automation
website: https://jakehandy.com/
---
