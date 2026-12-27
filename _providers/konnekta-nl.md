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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/konnekta-nl/security/konnekta-nl-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/konnekta-nl-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/konnekta-nl/llms/konnekta-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/konnekta-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/konnekta-nl/mcp/konnekta-nl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/konnekta-nl-mcp.yml
- group: auth
  href: https://artifacts.apis.io/konnekta-nl/well-known/konnekta-nl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/konnekta-nl-security.txt
- group: auth
  href: https://artifacts.apis.io/konnekta-nl/well-known/konnekta-nl-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/konnekta-nl-app-security.txt
- group: agent
  href: https://artifacts.apis.io/konnekta-nl/well-known/konnekta-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/konnekta-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/konnekta-nl/hosts/konnekta-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/konnekta-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/konnekta-nl/vendors/konnekta-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/konnekta-nl-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.konnekta.nl/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://konnekta.nl/juridisch/privacy
- group: start
  title: ''
  type: Login
  url: https://app.konnekta.nl/login
- group: auth
  href: https://artifacts.apis.io/konnekta-nl/security/konnekta-nl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/konnekta-nl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/konnekta-nl/security/konnekta-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/konnekta-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://konnekta.nl/
coverage:
  checked: '2026-11-14'
  detail: The main website returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://konnekta.nl/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Konnekta provides AI‑enhanced software integrations for Dutch SMBs, connecting accounting, payroll and invoicing systems such as Exact Online, Moneybird, AFAS, Yuki, and more with AI assistants like ChatGPT and Claude. Their platform offers a low‑code portal, ROI calculator, and custom integration services, hosted on 100 % NL infrastructure, compliant with GDPR and Dutch regulations.
layout: provider
mcp_servers:
- description: Remote MCP server at app.konnekta.nl requiring OAuth.
  name: Konnekta MCP Server
  slug: konnekta-nl-mcp-yml
modified: '2026-11-13'
name: Konnekta
nav: Providers
network: true
overview: Konnekta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Integration, Accounting, Dutch, and Small Business.
random_paper: 2
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 15.1
      score: 22.1
      weight: 0.15
    base: 13.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 65.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/konnekta-nl/konnekta-nl-2026-12-08T223324.png
security:
- kind: domain-security
  name: Konnekta Domain Security
  slug: konnekta-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Konnekta Vulnerability Disclosure
  slug: konnekta-nl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: konnekta-nl
tags:
- Artificial Intelligence
- Integration
- Accounting
- Dutch
- Small Business
website: https://konnekta.nl/
---
