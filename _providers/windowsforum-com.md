---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/windowsforum-com/llms/windowsforum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/windowsforum-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/windowsforum-com/well-known/windowsforum-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/windowsforum-com-status-security.txt
- group: auth
  href: https://artifacts.apis.io/windowsforum-com/well-known/windowsforum-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/windowsforum-com-security.txt
- group: auth
  href: https://artifacts.apis.io/windowsforum-com/well-known/windowsforum-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/windowsforum-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/windowsforum-com/well-known/windowsforum-com-bsod-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/windowsforum-com-bsod-security.txt
- group: agent
  href: https://artifacts.apis.io/windowsforum-com/well-known/windowsforum-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/windowsforum-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/windowsforum-com/hosts/windowsforum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/windowsforum-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/windowsforum-com/vendors/windowsforum-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/windowsforum-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://windowsforum.com/help/terms/
- group: operate
  title: ''
  type: Support
  url: https://windowsforum.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.windowsforum.com/
- group: auth
  title: ''
  type: Security
  url: https://windowsforum.com/news/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://windowsforum.com/help/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://windowsforum.com/news/
- group: start
  title: ''
  type: Login
  url: https://windowsforum.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://windowsforum.com/help/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://windowsforum.com/docs/ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://windowsforum.com/whats-new/
- group: auth
  href: https://artifacts.apis.io/windowsforum-com/security/windowsforum-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/windowsforum-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/windowsforum-com/security/windowsforum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/windowsforum-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://windowsforum.com/
coverage:
  checked: '2026-11-28'
  detail: Provider's documentation pages are HTML and the attempted OpenAPI fetches returned HTML access‑denied pages, with no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://api.windowsforum.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Windows Forum is an independent community platform for Windows users, administrators, developers, and enthusiasts. Founded on 22 July 2005, it offers peer support, technical discussions, tutorials, news, and AI‑assisted tools. The site is owned and operated by Fara Technologies LLC and participates in the Microsoft AI Cloud Partner Program. It is funded through advertising, member donations, and affiliate links.
image: https://windowsforum.com/styles/brand_logo/wf-social-preview.png
layout: provider
modified: '2026-11-28'
name: Windows Forum
nav: Providers
network: true
overview: 'Windows Forum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Forums, Windows Support, Software Help, Security Alerts, and Tutorials.


  Windows Forum''s developer surface includes support, getting-started guide, documentation, changelog, and 17 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 67.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Windows Forum Domain Security
  slug: windowsforum-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Windows Forum Vulnerability Disclosure
  slug: windowsforum-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: windowsforum-com
tags:
- Forums
- Windows Support
- Software Help
- Security Alerts
- Tutorials
- Networking
- Hardware
- Gaming
website: https://windowsforum.com/
---
