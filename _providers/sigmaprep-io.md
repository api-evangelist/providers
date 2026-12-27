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
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Sigma Prep platform offering practice questions and test resources.
  name: Sigma Prep API
  slug: sigma-prep-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/sigmaprep-io/llms/sigmaprep-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigmaprep-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sigmaprep-io/mcp/sigmaprep-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sigmaprep-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/sigmaprep-io/hosts/sigmaprep-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigmaprep-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sigmaprep-io/vendors/sigmaprep-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sigmaprep-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sigmaprep.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sigmaprep.io/privacy
- group: start
  title: ''
  type: Login
  url: https://www.sigmaprep.io/login
- group: company
  title: ''
  type: Blog
  url: https://www.sigmaprep.io/blog
- group: auth
  href: https://artifacts.apis.io/sigmaprep-io/security/sigmaprep-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigmaprep-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigmaprep.io/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 405
    url: https://www.sigmaprep.io/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Sigma Prep is an online SAT Math preparation platform offering over 7,300 practice questions, 24 full-length adaptive tests, and video solutions for each problem. Subscribers receive a personalized study plan, a 14‑day money‑back guarantee, and unlimited access to worksheets across subjects. The service is operated by Sigma Prep LLC and targets high‑school students preparing for the digital SAT Math section.
image: https://www.sigmaprep.io/og-image.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at www.sigmaprep.io.
  name: Sigma Prep MCP Server
  slug: sigmaprep-io-mcp-yml
modified: '2026-11-24'
name: Sigma Prep
nav: Providers
network: true
overview: 'Sigma Prep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, SAT, Test Prep, E-Learning, and Company.


  Sigma Prep''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 12.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sigma Prep Domain Security
  slug: sigmaprep-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sigmaprep-io
tags:
- Education
- SAT
- Test Prep
- E-Learning
- Company
website: https://sigmaprep.io/
---
