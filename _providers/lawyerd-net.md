---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    markdown_negotiation: true
    mcp_registry_listing: listed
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
- description: Lawyerd provides supervised legal content removal services and cybersecurity SaaS; API documentation is available via their JavaScript‑rendered site.
  name: Lawyerd API
  slug: lawyerd-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lawyerd-net/plans/lawyerd-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawyerd-net-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lawyerd-net/security/lawyerd-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lawyerd-net-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/lawyerd-net/llms/lawyerd-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawyerd-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/lawyerd-net/mcp/lawyerd-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lawyerd-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/lawyerd-net/well-known/lawyerd-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lawyerd-net-security.txt
- group: agent
  href: https://artifacts.apis.io/lawyerd-net/well-known/lawyerd-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lawyerd-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/lawyerd-net/hosts/lawyerd-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawyerd-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/lawyerd-net/vendors/lawyerd-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lawyerd-net-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lawyerd.net/news/
- group: start
  title: ''
  type: Login
  url: https://app.lawyerd.net/login
- group: auth
  href: https://artifacts.apis.io/lawyerd-net/security/lawyerd-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lawyerd-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lawyerd-net/security/lawyerd-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawyerd-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawyerd.net/
- group: docs
  title: ''
  type: Documentation
  url: https://lawyerd.net/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://lawyerd.net/abuse-contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawyerd.net/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawyerd.net/terms-of-service/
coverage:
  checked: '2026-11-15'
  detail: Provider's documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://lawyerd.net/blog/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Lawyerd provides supervised legal content removal services across multiple jurisdictions, handling defamation, clone sites, DMCA, GDPR and Berne Convention takedowns for iGaming operators, game studios, crypto businesses, creators, e‑commerce brands and public figures. It also offers a cybersecurity SaaS for law firms to protect against social‑engineering data theft.
image: https://lawyerd.net/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.lawyerd.net.
  name: Lawyerd MCP Server
  slug: lawyerd-net-mcp-yml
modified: '2026-11-15'
name: Lawyerd
nav: Providers
network: true
overview: 'Lawyerd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Content Removal, Defamation, DMCA, and GDPR.


  Lawyerd''s developer surface includes documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Lawyerd Plans Pricing
  plan_count: 3
  slug: lawyerd-net-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 23.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 78.3
    operational_transparency: 9.5
  previous_composite: 24.9
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/lawyerd-net/lawyerd-net-2026-12-08T224037.png
security:
- kind: domain-security
  name: Lawyerd Domain Security
  slug: lawyerd-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lawyerd Vulnerability Disclosure
  slug: lawyerd-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lawyerd-net
tags:
- Legal Tech
- Content Removal
- Defamation
- DMCA
- GDPR
- Cybersecurity
website: https://lawyerd.net/
---
