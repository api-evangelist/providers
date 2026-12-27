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
    auth_clarity: bearer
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, authenticated Model Context Protocol server for managing assessments, reviewing candidates, and analyzing hiring data. Streamable-HTTP transport; Bearer MeritFirst API key (mf_) required.
  name: MeritFirst MCP
  slug: meritfirst-mcp
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/meritfirst/security/meritfirst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meritfirst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meritfirst.us
- group: start
  title: ''
  type: SignUp
  url: https://meritfirst.us/login?signup=true
- group: start
  title: ''
  type: Login
  url: https://meritfirst.us/login
- group: auth
  title: ''
  type: Security
  url: https://www.meritfirst.us/security
- group: agent
  href: https://artifacts.apis.io/meritfirst/mcp/meritfirst-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meritfirst-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meritfirst/well-known/meritfirst-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meritfirst-well-known.yml
- group: auth
  href: https://artifacts.apis.io/meritfirst/well-known/meritfirst-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meritfirst-security.txt
- group: auth
  href: https://artifacts.apis.io/meritfirst/authentication/meritfirst-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meritfirst-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meritfirst/security/meritfirst-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meritfirst-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/meritfirst/llms/meritfirst-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meritfirst-llms.txt
created: '2026-07-17'
description: MeritFirst is a skills-based hiring platform that replaces resume- and credential-based recruiting with practical, real-world assessments. Candidates prove their craft through work samples (Build, Try, Get Seen) and companies evaluate and match them on demonstrated ability rather than pedigree. MeritFirst exposes a hosted, authenticated Model Context Protocol (MCP) server so agents and tools can manage assessments, review candidates, and analyze hiring data. Backed by 8VC and Slow Ventures.
image: https://www.meritfirst.us/images/logo.svg
layout: provider
mcp_servers:
- description: Connect to MeritFirst to manage assessments, review candidates, and analyze hiring data.
  name: Meritfirst MCP Server
  slug: us-meritfirst-mcp
modified: '2026-07-20'
name: Meritfirst
nav: Providers
network: true
overview: 'Meritfirst is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Assessment, and Talent.


  Meritfirst''s developer surface includes signup flow, authentication, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 11.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 12.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meritfirst/meritfirst-2026-08-07T172605.png
security:
- kind: authentication
  name: Meritfirst Authentication
  slug: meritfirst-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Meritfirst Domain Security
  slug: meritfirst-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Meritfirst Vulnerability Disclosure
  slug: meritfirst-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meritfirst
tags:
- Company
- Hiring
- Recruiting
- Assessment
- Talent
- Skills-Based Hiring
- MCP
website: https://meritfirst.us
---
