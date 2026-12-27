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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/bold-security/security/bold-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bold-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bold-security/security/bold-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bold-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bold-security/security/bold-security-trust-center.yml
  title: ''
  type: Compliance
  url: security/bold-security-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/bold-security/llms/bold-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bold-security-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.bold.security/
- group: company
  title: ''
  type: Blog
  url: https://www.bold.security/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bold.security/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.bold.security/login
- group: start
  title: ''
  type: SignUp
  url: https://www.bold.security/get-a-demo
- group: operate
  title: ''
  type: Support
  url: https://www.bold.security/get-a-demo
- group: other
  href: https://artifacts.apis.io/bold-security/privacy/bold-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bold-security-privacy-policy.yml
created: '2026-07-17'
description: Bold Security provides real-time, on-device (endpoint) data security. Its on-device AI classifies data interactions across every application in real time and detects and prevents user- and AI-agent-driven data exfiltration before sensitive data leaves the endpoint, without requiring policy configuration or cloud round-trips. The platform gives security teams visibility into data movement, intent and risky-behavior analysis, and full-context investigation across employees and AI agents. Bold Security is ISO 27001 certified and SOC 2 compliant, and is a portfolio company of Bessemer Venture Partners. As of this profile the company publishes no public developer API, specification, or SDK; this entry captures its identity, security posture, and public properties.
image: https://cdn.prod.website-files.com/6696877e0376bfc5993d8902/691c923b17866b6031536337_2ad9fe4431a4d3c6fba51e835e317799_Bold%20-%20Share%20Image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bold.security over HTTP.
  name: Bold Security MCP Server
  slug: bold-security
modified: '2026-07-18'
name: Bold Security
nav: Providers
network: true
overview: 'Bold Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data Security, Endpoint Security, and Data Loss Prevention.


  Bold Security''s developer surface includes engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.63
      facet: regulatory
      mean: 15.1
      score: 10.9
      weight: 0.15
    base: 14.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.84
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bold-security/bold-security-2026-07-25T203534.png
security:
- kind: domain-security
  name: Bold Security Domain Security
  slug: bold-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bold Security Trust Center
  slug: bold-security-trust-center
  summary_line: ISO 27001, SOC 2
slug: bold-security
tags:
- Company
- Artificial Intelligence
- Data Security
- Endpoint Security
- Data Loss Prevention
- AI Security
- Cybersecurity
website: https://www.bold.security/
---
