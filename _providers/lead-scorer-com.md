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
    mcp_server: documented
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/lead-scorer-com/authentication/lead-scorer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lead-scorer-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lead-scorer-com/llms/lead-scorer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lead-scorer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lead-scorer-com/mcp/lead-scorer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lead-scorer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lead-scorer-com/well-known/lead-scorer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lead-scorer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lead-scorer-com/hosts/lead-scorer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lead-scorer-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lead-scorer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lead-scorer.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://lead-scorer.com/blog/tags/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://lead-scorer.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://lead-scorer.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://lead-scorer.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/lead-scorer-com/security/lead-scorer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lead-scorer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lead-scorer.com
- group: docs
  title: ''
  type: Documentation
  url: https://lead-scorer.com/docs/mcp
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://lead-scorer.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: Lead Scorer by NYMPHAR.AI provides an AI-powered Sales Development Representative (SDR) platform tailored for solo founders and indie hackers. It autonomously discovers target companies, scores them, drafts personalized LinkedIn and email outreach, and manages a CRM pipeline. Users approve all communications before sending. Pricing starts with a free tier, with paid plans from €99/month offering additional credits and AI budget. The service integrates with MCP servers for AI agent orchestration.
image: https://lead-scorer.com/images/leadscorer-og-630.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lead-scorer.com requiring OAuth.
  name: Lead Scorer by NYMPHAR.AI MCP Server
  slug: lead-scorer-com-mcp-yml
modified: '2026-12-12'
name: Lead Scorer by NYMPHAR.AI
nav: Providers
network: true
overview: 'Lead Scorer by NYMPHAR.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI SDR, B2B Outreach, CRM Integration, and Content Creation.


  Lead Scorer by NYMPHAR.AI''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 18.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lead Scorer by NYMPHAR.AI Authentication
  slug: lead-scorer-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lead Scorer by NYMPHAR.AI Domain Security
  slug: lead-scorer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lead-scorer-com
tags:
- AI SDR
- B2B Outreach
- CRM Integration
- Content Creation
website: https://lead-scorer.com
---
