---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/qtcode-io/plans/qtcode-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qtcode-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/qtcode-io/llms/qtcode-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qtcode-io-llms.txt
- group: other
  href: https://artifacts.apis.io/qtcode-io/a2a/qtcode-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/qtcode-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/qtcode-io/well-known/qtcode-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/qtcode-io-security.txt
- group: agent
  href: https://artifacts.apis.io/qtcode-io/well-known/qtcode-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qtcode-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/qtcode-io/hosts/qtcode-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qtcode-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/qtcode-io/vendors/qtcode-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qtcode-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qtcode.io/terms
- group: auth
  title: ''
  type: Security
  url: https://qtcode.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qtcode.io/privacy
- group: start
  title: ''
  type: Login
  url: https://qtcode.io/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://qtcode.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://qtcode.io/changelog
- group: auth
  href: https://artifacts.apis.io/qtcode-io/security/qtcode-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qtcode-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qtcode-io/security/qtcode-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qtcode-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qtcode.io/
coverage:
  checked: '2026-12-25'
  detail: Documentation page https://qtcode.io/docs is reachable but provides no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://qtcode.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: QTcode QR Code provides a free and paid platform for creating animated, dynamic QR codes that can be edited after printing. Users can generate static or animated QR codes, customize with logos, and integrate AI tools like Claude and ChatGPT via the MCP. The service offers a free tier with basic features and a Pro plan with advanced effects, video exports, and unlimited designs. It includes analytics, link editing, and a marketplace of QR code styles, targeting marketers, developers, and creators looking to embed scannable media in digital and physical content.
image: https://qtcode.io/og-image.jpg
layout: provider
modified: '2026-12-25'
name: QTcode QR Code
nav: Providers
network: true
overview: 'QTcode QR Code is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include QR Codes, Animation, AI Integration, Marketing, and Developers.


  QTcode QR Code''s developer surface includes documentation, changelog, and 14 more developer resources.'
plans:
- name: QTcode QR Code Plans Pricing
  plan_count: 2
  slug: qtcode-io-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 20.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 23.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QTcode QR Code Domain Security
  slug: qtcode-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: QTcode QR Code Vulnerability Disclosure
  slug: qtcode-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: qtcode-io
tags:
- QR Codes
- Animation
- AI Integration
- Marketing
- Developers
website: https://qtcode.io/
---
