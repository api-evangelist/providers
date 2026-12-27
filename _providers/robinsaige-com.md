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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Robin Saige services
  name: Robin Saige API
  slug: robin-saige-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/robinsaige-com/llms/robinsaige-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robinsaige-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/robinsaige-com/well-known/robinsaige-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/robinsaige-com-security.txt
- group: agent
  href: https://artifacts.apis.io/robinsaige-com/well-known/robinsaige-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/robinsaige-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/robinsaige-com/hosts/robinsaige-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robinsaige-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/robinsaige-com/vendors/robinsaige-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robinsaige-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://robinsaige.com/s/cloud.hstgr.srv1024618.aval/trust
- group: start
  title: ''
  type: SignUp
  url: https://robinsaige.com/s/bot.qed/register
- group: auth
  title: ''
  type: Security
  url: https://robinsaige.com/s/co.promptguard/security
- group: start
  title: ''
  type: Sandbox
  url: https://robinsaige.com/s/com.ableandagent/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robinsaige.com/s/ca.movahedi/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://robinsaige.com/s/ai.last-price/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://robinsaige.com/s/az.trend/news
- group: docs
  title: ''
  type: Documentation
  url: https://robinsaige.com/s/ai.ankra/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://robinsaige.com/s/com.aditus.developers/developer-portal
- group: company
  title: ''
  type: Blog
  url: https://robinsaige.com/s/ai.radixia/blog
- group: docs
  title: ''
  type: APIReference
  url: https://robinsaige.com/s/ai.beexcellent/reference
- group: auth
  href: https://artifacts.apis.io/robinsaige-com/security/robinsaige-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/robinsaige-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/robinsaige-com/security/robinsaige-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robinsaige-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robinsaige.com/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common spec locations.
  evidence:
  - status: 200
    url: https://robinsaige.com/s/ai.beexcellent/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Robin Saige is an automated monitoring service that probes every server listed in the MCP registry on a weekly basis. It evaluates each endpoint and produces a clear verdict – allow, warn, or block – to help developers and security teams understand the risk posture of the APIs they rely on. The platform emphasizes transparency, providing concise summaries of each service’s behavior and security status, and aims to improve overall API ecosystem health through continuous observation and reporting.
image: https://robinsaige.com/static/og.png?v=3
layout: provider
modified: '2026-11-23'
name: Robin Saige
nav: Providers
network: true
overview: 'Robin Saige is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Security, Automation, and Transparency.


  Robin Saige''s developer surface includes signup flow, sandbox, pricing, documentation, engineering blog, API reference, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 15.1
      score: 17.5
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 22.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Robin Saige Domain Security
  slug: robinsaige-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Robin Saige Vulnerability Disclosure
  slug: robinsaige-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: robinsaige-com
tags:
- Monitoring
- Security
- Automation
- Transparency
website: https://robinsaige.com/
---
