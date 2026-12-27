---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/proscendia-com/mcp/proscendia-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/proscendia-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/proscendia-com/llms/proscendia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proscendia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/proscendia-com/hosts/proscendia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proscendia-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proscendia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proscendia.com/privacy
- group: auth
  href: https://artifacts.apis.io/proscendia-com/security/proscendia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proscendia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proscendia.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://proscendia.com/ai-agent-development-cost
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Naresh084
- group: commercial
  href: https://artifacts.apis.io/proscendia-com/terms/proscendia-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/proscendia-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/proscendia-com/privacy/proscendia-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proscendia-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/proscendia-com/data-license/proscendia-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/proscendia-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP specifications were found on the provider's hosts, and the API subdomain api.proscendia.com does not resolve.
  evidence:
  - status: 0
    url: https://api.proscendia.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: Proscendia is an AI agent consultancy that builds autonomous AI agents to automate work inside customers’ own systems. The company emphasizes open‑source tools, publishing projects such as ClaudeGate and Cowork on GitHub, and offers transparent pricing for AI‑agent development. Their site describes a four‑step engagement process, showcases open‑source code, and provides a Calendly link for consultations.
image: https://proscendia.com/og.jpg
layout: provider
modified: '2026-10-30'
name: proscendia-com
nav: Providers
network: true
overview: 'proscendia-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Consultancy, and Open Source.


  proscendia-com''s developer surface includes pricing and 11 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.61
  coverage:
    artifact_dirs: 20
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: proscendia-com Authentication
  slug: proscendia-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: proscendia-com Domain Security
  slug: proscendia-com-domain-security
  summary_line: TLSv1.3
slug: proscendia-com
tags:
- Company
- Artificial Intelligence
- Agents
- Consultancy
- Open Source
- Automation
website: https://proscendia.com/
---
