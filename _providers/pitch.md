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
    dynamic_client_registration: false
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
  score: 23.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://pitch.com
- group: operate
  title: ''
  type: Support
  url: https://help.pitch.com
- group: company
  title: ''
  type: Blog
  url: https://pitch.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pitch.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pitch.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitch.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitch.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://pitch.com/security-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/pitch/security/pitch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pitch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pitch/security/pitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pitch/well-known/pitch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pitch-security.txt
- group: agent
  href: https://artifacts.apis.io/pitch/well-known/pitch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pitch-well-known.yml
- group: agent
  href: https://artifacts.apis.io/pitch/llms/pitch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pitch-llms.txt
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.pitch.com/mcp
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://help.pitch.com/en/articles/16849368-an-overview-of-pitch-s-mcp
- group: commercial
  href: https://artifacts.apis.io/pitch/terms/pitch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pitch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pitch/privacy/pitch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pitch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pitch/eligibility/pitch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pitch-eligibility.yml
created: '2026-07-17'
description: Pitch is a collaborative presentation software company (pitch.com) that builds a fast, web-based tool for teams to create, share, and present decks together in real time, with templates, brand controls, live collaboration, analytics, and in-product integrations. Backed by Index Ventures and tracked in the API Evangelist network. As of this profile Pitch publishes no public developer API, OpenAPI specification, SDK, or MCP server; enrichment here captured its published security and identity surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pitch.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-13'
name: Pitch
nav: Providers
network: true
overview: 'Pitch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Presentations, Productivity, and Collaboration.


  Pitch''s developer surface includes support, engineering blog, pricing, and 15 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 17.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 23.8
  previous_composite: 18.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pitch/pitch-2026-09-02T151324.png
security:
- kind: domain-security
  name: Pitch Domain Security
  slug: pitch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pitch Vulnerability Disclosure
  slug: pitch-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pitch
tags:
- Company
- Business Applications
- Presentations
- Productivity
- Collaboration
- Software-as-a-Service
website: https://pitch.com
---
