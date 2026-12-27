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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation and reference for StaaS Fund services.
  name: StaaS Fund API
  slug: staas-fund-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/staas-fund/changelog/staas-fund-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/staas-fund-changelog.yml
- group: auth
  href: https://artifacts.apis.io/staas-fund/security/staas-fund-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/staas-fund-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/staas-fund/conformance/staas-fund-conformance.yml
  title: ''
  type: Conformance
  url: conformance/staas-fund-conformance.yml
- group: agent
  href: https://artifacts.apis.io/staas-fund/llms/staas-fund-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/staas-fund-llms.txt
- group: auth
  href: https://artifacts.apis.io/staas-fund/well-known/staas-fund-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/staas-fund-security.txt
- group: agent
  href: https://artifacts.apis.io/staas-fund/well-known/staas-fund-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/staas-fund-well-known.yml
- group: other
  href: https://artifacts.apis.io/staas-fund/hosts/staas-fund-hosts.yml
  title: ''
  type: Hosts
  url: hosts/staas-fund-hosts.yml
- group: other
  href: https://artifacts.apis.io/staas-fund/vendors/staas-fund-vendors.yml
  title: ''
  type: Vendors
  url: vendors/staas-fund-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://staas.fund/dashboards/support/
- group: start
  title: ''
  type: Sandbox
  url: https://staas.fund/agent-library/glossary/sandbox/
- group: build
  title: ''
  type: SDKs
  url: https://staas.fund/agent-library/glossary/sdk/
- group: company
  title: ''
  type: Newsroom
  url: https://staas.fund/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://staas.fund/task-manager/changelog/
- group: auth
  href: https://artifacts.apis.io/staas-fund/security/staas-fund-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/staas-fund-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/staas-fund/security/staas-fund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staas-fund-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://staas.fund/
- group: docs
  title: ''
  type: Documentation
  url: https://staas.fund/agent-library/guides/
- group: company
  title: ''
  type: Blog
  url: https://staas.fund/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://staas.fund/agent-library/product/pricing-strategist/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://staas.fund/agent-library/legal/privacy-officer/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://staas.fund/agent-library/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: StaaS Fund is an AI agent workshop and consulting fund that provides free hands‑on training, assessments, and tools for building and deploying AI agents. The site offers workshops, data‑maturity and AI‑maturity assessments, security guidance, ROI calculators, and a library of resources. Founded by Peter Saddington, the fund has delivered over $1.7M in AI projects and supports startups and enterprises in adopting responsible AI automation.
image: https://staas.fund/ai-workshop/halperbot.png
layout: provider
modified: '2026-11-25'
name: StaaS Fund
nav: Providers
network: true
overview: 'StaaS Fund is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Training, Agents, and Fund.


  StaaS Fund''s developer surface includes changelog, support, sandbox, documentation, engineering blog, pricing, and 14 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StaaS Fund Domain Security
  slug: staas-fund-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: StaaS Fund Vulnerability Disclosure
  slug: staas-fund-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: staas-fund
tags:
- Artificial Intelligence
- Consulting
- Training
- Agents
- Fund
website: https://staas.fund/
---
