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
    consent_identity: signal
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
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/fed10/security/fed10-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fed10-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.fed10.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://www.fed10.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fed10.ai/privacy
- group: start
  title: Book a demo
  type: SignUp
  url: https://calendly.com/armand-fed10/fed10-demos-1
- group: other
  href: https://artifacts.apis.io/fed10/privacy/fed10-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fed10-privacy-policy.yml
created: '2026-07-17'
description: Fed10 is a legislative-intelligence and government-affairs platform staffed by AI agents. It continuously monitors legislation across U.S. state legislatures and Congress, flags regulatory threats and opportunities relevant to a company's business, and delivers actionable policy insights — the analysis a $500/hour policy consultant produces in days, returned in seconds. Founded in 2026 by three former lobbyists and backed by Y Combinator (Winter 2026), Fed10 packages bill tracking, amendment analysis, compliance-gap assessment, and continuous legislative monitoring into an agentic workflow for public-affairs and compliance teams.
image: https://www.fed10.ai/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fed10.ai over HTTP.
  name: Fed10 MCP Server
  slug: fed10
modified: '2026-10-06'
name: Fed10
nav: Providers
network: true
overview: 'Fed10 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Legislative Intelligence, Government Affairs, and Public Policy.


  Fed10''s developer surface includes engineering blog, signup flow, and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 13.3
      score: 4.4
      weight: 0.15
    base: 8.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 7.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fed10/fed10-2026-07-25T214310.png
security:
- kind: domain-security
  name: Fed10 Domain Security
  slug: fed10-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fed10
tags:
- Company
- Government
- Legislative Intelligence
- Government Affairs
- Public Policy
- AI Agents
- GovTech
- Regulatory Compliance
- Bill Tracking
- Y Combinator
website: https://www.fed10.ai
---
