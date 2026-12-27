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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://cofia.ai/blog/
- group: agent
  href: https://artifacts.apis.io/cofia/well-known/cofia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cofia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cofia/well-known/cofia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cofia-security.txt
- group: auth
  href: https://artifacts.apis.io/cofia/security/cofia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cofia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cofia/security/cofia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cofia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cofia.ai
- group: auth
  title: ''
  type: Security
  url: https://cofia.ai/security
created: '2026-07-17'
description: Cofia is an AI automation platform that learns how a team actually works and automatically builds custom workflow automations without manual setup. By monitoring system events and recognizing repetitive patterns, Cofia proposes and assembles custom agents for tasks like prospect list building, outreach and follow-ups, recruiting pipeline management, and data report creation. The company markets itself as "AI automations that implement themselves." Cofia is a Y Combinator (Winter 2026) company based in New York City, founded by Moses Wayne (formerly Engineering Director at Duolingo) and Paola Martinez (formerly Senior Product Manager at Brilliant.org). It was added to the API Evangelist network as a portfolio-lead stub and enriched with what the company publishes publicly. As of this pass Cofia exposes no public developer API, OpenAPI specification, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cofia.png
layout: provider
modified: '2026-10-06'
name: Cofia
nav: Providers
network: true
overview: 'Cofia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Workflow Automation, and Agents.


  Cofia''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.03
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.0
  provenance: null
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
screenshot: https://apis.io/screenshots/cofia/cofia-2026-07-25T205956.png
security:
- kind: domain-security
  name: Cofia Domain Security
  slug: cofia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cofia Vulnerability Disclosure
  slug: cofia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cofia
tags:
- Company
- Artificial Intelligence
- Automation
- Workflow Automation
- Agents
- Productivity
- Y Combinator
website: https://cofia.ai
---
