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
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 14.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Internet censorship measurements, incidents, and ISP-level blocking data across 126 countries
  name: Voidly
  slug: voidly
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://voidly.ai/press
- group: company
  title: ''
  type: BlogRSS
  url: https://voidly.ai/incidents/feed.xml
- group: other
  href: https://artifacts.apis.io/voidly/a2a/voidly-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/voidly-a2a.yml
- group: auth
  href: https://artifacts.apis.io/voidly/security/voidly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voidly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voidly/security/voidly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voidly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voidly.ai/api-docs
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: operate
  title: ''
  type: Support
  url: mailto:support@voidly.ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://voidly.ai/.well-known/skills/index.json
created: '2026-05-28'
description: Internet censorship measurements, incidents, and ISP-level blocking data across 126 countries
layout: provider
mcp_servers:
- description: Remote MCP server at api.voidly.ai over HTTP; 54 tools listed.
  name: Voidly MCP Server
  slug: voidly
modified: '2026-10-06'
name: Voidly
nav: Providers
network: true
overview: 'Voidly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data, Public APIs, and A2A.


  Voidly''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 13.3
      score: 16.7
      weight: 0.15
    base: 10.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 46.7
    operational_transparency: 9.5
  previous_composite: 10.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voidly/voidly-2026-06-20T201129.png
security:
- kind: domain-security
  name: Voidly Domain Security
  slug: voidly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Voidly Vulnerability Disclosure
  slug: voidly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: voidly
tags:
- Open Data
- Public APIs
- A2A
website: https://voidly.ai/api-docs
---
