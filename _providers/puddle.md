---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/puddle/security/puddle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/puddle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/puddle/security/puddle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puddle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usepuddle.com
- group: auth
  href: https://artifacts.apis.io/puddle/well-known/puddle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/puddle-security.txt
- group: auth
  href: https://artifacts.apis.io/puddle/well-known/puddle-security.txt
  title: ''
  type: Security
  url: well-known/puddle-security.txt
- group: agent
  href: https://artifacts.apis.io/puddle/llms/puddle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puddle-llms.txt
- group: agent
  href: https://artifacts.apis.io/puddle/well-known/puddle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/puddle-well-known.yml
- group: start
  title: ''
  type: Login
  url: https://usepuddle.com/login
created: '2026-07-17'
description: Puddle is a technical-interview platform for evaluating software-engineering candidates in real-world, AI-enabled conditions. Candidates work through live coding assessments inside a sandboxed environment with an integrated IDE and terminal, and are free to use modern AI tools (such as Claude Code) during the session. Puddle captures detailed signals about how a candidate approaches a problem across structured phases (problem discussion, architecture, implementation, and debrief) and produces an outcome report with confidence scores, focus and iteration-pace metrics, and hiring recommendations. It is sold as a B2B SaaS recruitment-assessment tool via demo and early-access waitlist. Puddle was surfaced as an a16z portfolio company and added to the API Evangelist network. As of this pass Puddle publishes no public API, developer documentation, SDK, or OpenAPI surface; the profile below captures its verifiable public web and security presence.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/puddle.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.usepuddle.com over HTTP.
  name: Puddle MCP Server
  slug: puddle
modified: '2026-07-20'
name: Puddle
nav: Providers
network: true
overview: Puddle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technical Interviews, Hiring, Developer Assessment, and Recruiting.
random_paper: 38
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 9.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.63
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 8.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/puddle/puddle-2026-09-02T152315.png
security:
- kind: domain-security
  name: Puddle Domain Security
  slug: puddle-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Puddle Vulnerability Disclosure
  slug: puddle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: puddle
tags:
- Company
- Technical Interviews
- Hiring
- Developer Assessment
- Recruiting
- Artificial Intelligence
- Coding Assessment
website: https://usepuddle.com
---
