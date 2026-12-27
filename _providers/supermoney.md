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
    consent_identity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.supermoney.com/security
- group: design
  href: https://artifacts.apis.io/supermoney/conformance/supermoney-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supermoney-conformance.yml
- group: other
  href: https://artifacts.apis.io/supermoney/hosts/supermoney-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/supermoney-hosts.yml
- group: other
  href: https://artifacts.apis.io/supermoney/vendors/supermoney-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/supermoney-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.supermoney.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.supermoney.com/sign-up-bonuses-are-on-the-up-with-ihg-credit-cards
- group: auth
  title: ''
  type: Security
  url: https://www.supermoney.com/security
- group: auth
  href: https://artifacts.apis.io/supermoney/security/supermoney-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supermoney-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/supermoney/security/supermoney-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supermoney-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/supermoney/security/supermoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supermoney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.supermoney.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.supermoney.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.supermoney.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.supermoney.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.supermoney.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.supermoney.com/topics/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.supermoney.com/pricing
coverage:
  checked: '2026-12-22'
  detail: Pricing page required JavaScript rendering and did not expose a machine‑readable API specification.
  evidence:
  - status: 200
    url: https://www.supermoney.com/pricing
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-22'
description: SuperMoney is a personal‑finance application that helps users manage budgeting, credit, loans and savings through AI‑driven insights. Founded in 2013, the platform aggregates financial products, offers automated recommendations, and provides a super‑app for tracking accounts, credit scores and financial goals, aiming to reduce money‑stress for millions of members.
image: https://www.supermoney.com/images/graphics/ogimage-generic.png
layout: provider
modified: '2026-12-22'
name: Supermoney
nav: Providers
network: true
overview: 'Supermoney is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Personal Finance, Budgeting, and Artificial Intelligence.


  Supermoney''s developer surface includes signup flow, documentation, support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 15.1
      score: 31.0
      weight: 0.15
    base: 23.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Supermoney Domain Security
  slug: supermoney-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Supermoney Vulnerability Disclosure
  slug: supermoney-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Supermoney Trust Center
  slug: supermoney-trust-center
  summary_line: SOC 2, ISO 27001
slug: supermoney
tags:
- Company
- Finance
- Personal Finance
- Budgeting
- Artificial Intelligence
website: https://www.supermoney.com
---
