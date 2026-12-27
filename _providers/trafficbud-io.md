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
api_count: 1
apis:
- description: TrafficBud provides SEO tools and AI-driven insights via a platform; documentation is at the Learn section but no public machine-readable API spec was found.
  name: TrafficBud API
  slug: trafficbud-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trafficbud-io/llms/trafficbud-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trafficbud-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/trafficbud-io/well-known/trafficbud-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trafficbud-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/trafficbud-io/hosts/trafficbud-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trafficbud-io-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.trafficbud.io/register
- group: auth
  href: https://artifacts.apis.io/trafficbud-io/security/trafficbud-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trafficbud-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trafficbud.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trafficbud.io/learn/
- group: docs
  title: ''
  type: APIReference
  url: https://www.trafficbud.io/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://www.trafficbud.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trafficbud.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trafficbud.io/privacy
- group: auth
  href: https://artifacts.apis.io/trafficbud-io/security/trafficbud-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trafficbud-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trafficbud.io/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec was found despite probing common spec URLs on the API host.
  evidence:
  - status: 404
    url: https://www.trafficbud.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Archieboy Holdings, LLC operates TrafficBud, a platform that provides monthly SEO action plans based on real site data, Google Search Console integration, and AI-driven insights. It offers free audits, paid plans for ongoing monitoring, and tools like AI Visibility Checker and SEO MCP Server, helping businesses improve search traffic and content strategy.
image: https://www.trafficbud.io/static/img/site-image.png
layout: provider
modified: '2026-11-26'
name: Archieboy Holdings, LLC
nav: Providers
network: true
overview: 'Archieboy Holdings, LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Keyword Research, and Site Monitoring.


  Archieboy Holdings, LLC''s developer surface includes signup flow, documentation, API reference, engineering blog, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Archieboy Holdings, LLC Domain Security
  slug: trafficbud-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trafficbud-io
tags:
- SEO
- Keyword Research
- Site Monitoring
website: https://www.trafficbud.io/
---
