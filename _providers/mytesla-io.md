---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AI-agent-native Tesla vehicle control and intelligence.
  name: mytesla MCP
  slug: mytesla-mcp
- baseURL: https://mcp.mytesla.io
  baseurl_source: declared
  description: AI-agent-native Tesla vehicle control and intelligence.
  name: mytesla.io Api API
  slug: mytesla-io-api-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/mytesla-io/rules/mytesla-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mytesla-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mytesla-io/conformance/mytesla-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mytesla-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/mytesla-io/plans/mytesla-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mytesla-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mytesla-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/embay-llc/mytesla-mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/mytesla-io/authentication/mytesla-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mytesla-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/mytesla-io/llms/mytesla-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mytesla-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/mytesla-io/well-known/mytesla-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mytesla-io-security.txt
- group: auth
  href: https://artifacts.apis.io/mytesla-io/well-known/mytesla-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mytesla-io-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/mytesla-io/well-known/mytesla-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mytesla-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mytesla-io/hosts/mytesla-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mytesla-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mytesla-io/vendors/mytesla-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mytesla-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://mcp.mytesla.io/status
- group: start
  title: ''
  type: Login
  url: https://mcp.mytesla.io/login
- group: auth
  href: https://artifacts.apis.io/mytesla-io/security/mytesla-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mytesla-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mytesla-io/security/mytesla-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mytesla-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mytesla.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mytesla.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://mytesla.io/billing-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mytesla.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mytesla.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://mytesla.io/security
created: '2026-11-18'
description: Embay, LLC operates mytesla.io, an independent service that provides a Tesla MCP server allowing AI assistants like Claude and ChatGPT to control Tesla vehicles. The platform connects users' Tesla cars to AI, offering features such as command execution, state reading, and integration with calendars and weather. It is built on Tesla's official Fleet API, requires no installation, and offers free credits to start. Embay, LLC is not affiliated with Tesla, Inc., and the service emphasizes privacy and security.
image: https://mytesla.io/og-image.png?v=2
layout: provider
modified: '2026-11-18'
name: Embay, LLC
nav: Providers
network: true
overview: 'Embay, LLC publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including mytesla.io Api API, and 1 more. Tagged areas include Company, Artificial Intelligence, Automotive, Tesla, and MCP.


  The Embay, LLC catalog on APIs.io includes 1 Spectral governance ruleset.


  Embay, LLC''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: Embay, LLC Plans Pricing
  plan_count: 2
  slug: mytesla-io-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Embay, LLC API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: mytesla-io-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.01
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.3
    developer_ergonomics: 31.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.0
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Embay, LLC Authentication
  slug: mytesla-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Embay, LLC Domain Security
  slug: mytesla-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Embay, LLC Vulnerability Disclosure
  slug: mytesla-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mytesla-io
tags:
- Company
- Artificial Intelligence
- Automotive
- Tesla
- MCP
website: https://mytesla.io/
---
