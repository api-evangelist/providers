---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP Model Context Protocol server that gives an AI assistant tools to add and read papers, draft and check literature reviews, format citations, review claims and evidence, track re
  name: Prime-N MCP Server
  slug: prime-n-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/alphabitcore-io/rate-limits/alphabitcore-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alphabitcore-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/alphabitcore-io/conventions/alphabitcore-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alphabitcore-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alphabitcore-io/authentication/alphabitcore-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphabitcore-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alphabitcore-io/scopes/alphabitcore-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alphabitcore-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/alphabitcore-io/conformance/alphabitcore-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alphabitcore-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alphabitcore-io/llms/alphabitcore-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alphabitcore-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/alphabitcore-io/well-known/alphabitcore-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphabitcore-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/alphabitcore-io/hosts/alphabitcore-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alphabitcore-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/alphabitcore-io/integrations/alphabitcore-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alphabitcore-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/alphabitcore-io/security/alphabitcore-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphabitcore-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://primen.alphabitcore.io/en/
- group: docs
  title: ''
  type: Documentation
  url: https://primen.alphabitcore.io/en/docs.html
- group: operate
  title: ''
  type: Support
  url: https://primen.alphabitcore.io/en/support.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://primen.alphabitcore.io/en/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://primen.alphabitcore.io/en/terms.html
- group: start
  title: ''
  type: Login
  url: https://primen.alphabitcore.io/app/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/itechchoice/primen-claude
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://primen.alphabitcore.io/en/privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://primen.alphabitcore.io/en/security.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://primen.alphabitcore.io/en/privacy.html
- group: other
  title: ''
  type: ExitAssistance
  url: https://primen.alphabitcore.io/en/terms.html
created: '2026-12-24'
description: 'Prime-N is a research AI workspace that an AI assistant works inside over the Model Context Protocol: it reads the papers and files a user adds, answers with the page and quote, drafts literature reviews whose every citation is checked against the passage it cites, formats citations in APA, Harvard, MLA, Chicago, Vancouver, IEEE and Citation Style Language journal styles, and raises Crossref retraction alerts. Everything AI writes starts as a proposal and every change is a new version. It is served on the AlphaBitCore domain (primen.alphabitcore.io) and built by HORIZON PURPOSE SDN. BHD. of Kuala Lumpur, Malaysia; its remote MCP server is listed in the official MCP Registry as io.github.itechchoice/primen.'
image: https://primen.alphabitcore.io/assets/primen-icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at primen.alphabitcore.io over streamable HTTP requiring OAuth; 37 tools listed.
  name: Prime-N MCP Server
  slug: io-github-itechchoice-primen
modified: '2026-12-24'
name: Prime-N
nav: Providers
network: true
overview: 'Prime-N is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Citations, Literature Review, and MCP.


  Prime-N''s developer surface includes authentication, documentation, support, and 18 more developer resources.'
plans:
- name: Prime-N Plans Pricing
  plan_count: 0
  slug: alphabitcore-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Prime-N Rate Limits
  slug: alphabitcore-io-rate-limits
scopes:
- name: Prime-N Scopes
  scope_count: 2
  slug: alphabitcore-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.55
      facet: regulatory
      mean: 15.1
      score: 38.8
      weight: 0.15
    base: 24.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prime-N Authentication
  slug: alphabitcore-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Prime-N Domain Security
  slug: alphabitcore-io-domain-security
  summary_line: TLSv1.3
slug: alphabitcore-io
tags:
- Company
- Research
- Citations
- Literature Review
- MCP
- Artificial Intelligence
- Knowledge Management
website: https://primen.alphabitcore.io/en/
---
