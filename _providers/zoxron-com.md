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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://zoxron.com/legal/
- group: agent
  href: https://artifacts.apis.io/zoxron-com/llms/zoxron-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoxron-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoxron-com/well-known/zoxron-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoxron-com-security.txt
- group: agent
  href: https://artifacts.apis.io/zoxron-com/well-known/zoxron-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoxron-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoxron-com/hosts/zoxron-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoxron-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zoxron-com/vendors/zoxron-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoxron-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zoxron.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zoxron.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://zoxron.com/press/
- group: auth
  href: https://artifacts.apis.io/zoxron-com/security/zoxron-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoxron-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoxron-com/security/zoxron-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoxron-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zoxron.com/
- group: operate
  title: ''
  type: Support
  url: https://zoxron.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://zoxron.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoxron
coverage:
  checked: '2026-11-29'
  detail: The provider's documentation site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://zoxron.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Zoxron is a technology company that unifies business systems on Odoo and transforms ERP data into AI‑queryable formats. They provide Odoo implementation, automation of manual workflows, and migration of legacy ERP data to AI‑ready structures. Their services are senior‑handed, end‑to‑end, and self‑hosted, emphasizing data ownership, open portability, and long‑term sustainability.
image: https://zoxron.com/static/img/og-zoxron.95a4d4142762.png
layout: provider
modified: '2026-11-29'
name: Zoxron
nav: Providers
network: true
overview: 'Zoxron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Technology, ERP, Automation, Artificial Intelligence, and Odoo.


  Zoxron''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 13.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.01
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zoxron Domain Security
  slug: zoxron-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zoxron Vulnerability Disclosure
  slug: zoxron-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zoxron-com
tags:
- Technology
- ERP
- Automation
- Artificial Intelligence
- Odoo
website: https://zoxron.com/
---
