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
    consent_identity: signal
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
  score: 5.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hovhannes-io/security/hovhannes-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hovhannes-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/hovhannes-io/llms/hovhannes-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hovhannes-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hovhannes-io/mcp/hovhannes-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hovhannes-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/hovhannes-io/well-known/hovhannes-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hovhannes-io-security.txt
- group: agent
  href: https://artifacts.apis.io/hovhannes-io/well-known/hovhannes-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hovhannes-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hovhannes-io/hosts/hovhannes-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hovhannes-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hovhannes-io/vendors/hovhannes-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hovhannes-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hovhannes-io/security/hovhannes-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hovhannes-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hovhannes-io/security/hovhannes-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hovhannes-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hovhannes.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hovhannes.io/about
- group: company
  title: ''
  type: Blog
  url: https://hovhannes.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hovhannes.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hovhannes.io/privacy
coverage:
  checked: '2026-11-11'
  detail: The provider's site offers personal coaching services and contains no API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://hovhannes.io/
  reason: not-a-software-company
  state: none
created: '2026-11-11'
description: Hovhannes Hovhannisyan helps solo SaaS founders see what a change will break before they build it. He offers product clarity, sprint coaching, and tools to map decisions, ensuring founders ship the right features at the right time.
image: https://hovhannes.io/assets/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at hovhannes.io.
  name: Hovhannes Hovhannisyan MCP Server
  slug: hovhannes-io-mcp-yml
modified: '2026-11-11'
name: Hovhannes Hovhannisyan
nav: Providers
network: true
overview: 'Hovhannes Hovhannisyan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solo, Software-as-a-Service, Product Clarity, Founder Tools, and Coaching.


  Hovhannes Hovhannisyan''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hovhannes-io/hovhannes-io-2026-12-08T215156.png
security:
- kind: domain-security
  name: Hovhannes Hovhannisyan Domain Security
  slug: hovhannes-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hovhannes Hovhannisyan Vulnerability Disclosure
  slug: hovhannes-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hovhannes-io
tags:
- Solo
- Software-as-a-Service
- Product Clarity
- Founder Tools
- Coaching
website: https://hovhannes.io/
---
