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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Trakis provides an audit and compliance platform; API details are not publicly documented.
  name: Trakis API
  slug: trakis-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/trakis-io/security/trakis-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/trakis-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/trakis-io/llms/trakis-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trakis-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/trakis-io/mcp/trakis-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trakis-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/trakis-io/well-known/trakis-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trakis-io-security.txt
- group: agent
  href: https://artifacts.apis.io/trakis-io/well-known/trakis-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trakis-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/trakis-io/hosts/trakis-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trakis-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/trakis-io/vendors/trakis-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trakis-io-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://trakis.io/blog
- group: auth
  href: https://artifacts.apis.io/trakis-io/security/trakis-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trakis-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trakis-io/security/trakis-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trakis-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trakis.io/
- group: docs
  title: ''
  type: Documentation
  url: https://trakis.io/rules
- group: operate
  title: ''
  type: Support
  url: https://trakis.io/bot
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trakis.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trakis.io/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://trakis.io/about
- group: start
  title: ''
  type: SignUp
  url: https://trakis.io/signup
- group: commercial
  href: https://artifacts.apis.io/trakis-io/terms/trakis-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trakis-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trakis-io/privacy/trakis-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trakis-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trakis-io/eligibility/trakis-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trakis-io-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://trakis.io/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Trakis provides a free SEO audit tool for small websites, counting each SEO problem once and showing which pages are affected. It offers a simple interface to generate reports, integrates with AI assistants, and aims to help site owners and agencies quickly identify and fix issues. The service is free, with optional sign‑up via Google or email, and delivers audit results within an hour.
image: https://trakis.io/og.png?v=e
layout: provider
mcp_servers:
- description: Remote MCP server at trakis.io.
  name: trakis-io MCP Server
  slug: trakis-io-mcp-yml
modified: '2026-10-30'
name: trakis-io
nav: Providers
network: true
overview: 'trakis-io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Audit, Free, and Artificial Intelligence.


  trakis-io''s developer surface includes engineering blog, documentation, support, getting-started guide, signup flow, and 16 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 23.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trakis-io/trakis-io-2026-11-03T145010.png
security:
- kind: domain-security
  name: trakis-io Domain Security
  slug: trakis-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: trakis-io Vulnerability Disclosure
  slug: trakis-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trakis-io
tags:
- Company
- SEO
- Audit
- Free
- Artificial Intelligence
website: https://trakis.io/
---
