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
  score: 9.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.tatio.io/
- group: agent
  href: https://artifacts.apis.io/tatio/mcp/tatio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tatio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tatio/llms/tatio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tatio-llms.txt
- group: auth
  href: https://artifacts.apis.io/tatio/security/tatio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tatio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tatiohr/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tatio.info/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tatio.info/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: https://www.tatio.io/demo
created: '2026-07-17'
description: TaTiO is a recruitment and candidate-assessment platform that replaces traditional resume-based screening with immersive, AI-driven virtual job simulations. Candidates perform real job tasks - a forklift pre-shift check, a customer service call - so employers see how they actually work rather than how they describe themselves, producing a prediction score, a skills snapshot, and a report drawn from roughly 150 data points per candidate. The platform aims to increase application and engagement rates, reduce hiring mismatches, and integrate with existing hiring tools (ATS) so candidate status syncs automatically. TaTiO is a Techstars-backed company; its public website runs on Wix and exposes a hosted Wix Site MCP endpoint for agentic AI access.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tatio.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.tatio.io over HTTP; 7 tools listed.
  name: TaTiO MCP Server
  slug: tatio
modified: '2026-07-21'
name: TaTiO
nav: Providers
network: true
overview: 'TaTiO is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hiring, Recruiting, Candidate Assessment, and Job Simulations.


  TaTiO''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 7.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.46
  coverage:
    artifact_dirs: 5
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
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tatio/tatio-2026-09-02T162606.png
security:
- kind: domain-security
  name: TaTiO Domain Security
  slug: tatio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tatio
tags:
- Company
- Hiring
- Recruiting
- Candidate Assessment
- Job Simulations
- Human Resources
- Talent
- MCP
website: https://www.tatio.io/
---
