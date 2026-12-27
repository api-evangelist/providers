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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: verified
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
    mcp_server: verified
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
  score: 35.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The fastest continuous integration and continuous delivery platform
  name: Buddy
  slug: buddy
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/buddy/a2a/buddy-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/buddy-a2a.yml
- group: auth
  href: https://artifacts.apis.io/buddy/security/buddy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/buddy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/buddy/security/buddy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buddy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buddy.works/docs/api/getting-started/overview
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://buddy.works/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@buddy.works
- group: other
  href: https://artifacts.apis.io/buddy/compliance/buddy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/buddy-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://buddy.works/.well-known/agent-skills/index.json
created: '2026-05-28'
description: The fastest continuous integration and continuous delivery platform
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.buddy.works over HTTP.
  name: Buddy MCP Server
  slug: buddy
modified: '2026-05-28'
name: Buddy
nav: Providers
network: true
overview: 'Buddy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Continuous Integration, Developer Tools, Public APIs, and A2A.


  Buddy''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 11.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 46.7
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buddy/buddy-2026-06-20T173742.png
security:
- kind: domain-security
  name: Buddy Domain Security
  slug: buddy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Buddy Trust Center
  slug: buddy-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: buddy
tags:
- Continuous Integration
- Developer Tools
- Public APIs
- A2A
website: https://buddy.works/docs/api/getting-started/overview
---
