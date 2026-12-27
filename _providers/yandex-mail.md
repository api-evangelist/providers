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
- group: commercial
  href: https://artifacts.apis.io/yandex-mail/plans/yandex-mail-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yandex-mail-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://ya.cc/t/1cSZixjB3gkSva
- group: design
  href: https://artifacts.apis.io/yandex-mail/conformance/yandex-mail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yandex-mail-conformance.yml
- group: auth
  href: https://artifacts.apis.io/yandex-mail/well-known/yandex-mail-yandex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/yandex-mail-yandex-security.txt
- group: agent
  href: https://artifacts.apis.io/yandex-mail/well-known/yandex-mail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yandex-mail-well-known.yml
- group: other
  href: https://artifacts.apis.io/yandex-mail/hosts/yandex-mail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yandex-mail-hosts.yml
- group: auth
  href: https://artifacts.apis.io/yandex-mail/security/yandex-mail-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yandex-mail-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/yandex-mail/security/yandex-mail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yandex-mail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mail.yandex.com/
- group: docs
  title: ''
  type: Documentation
  url: https://360.yandex.com/mail/
- group: company
  title: ''
  type: Blog
  url: https://360.yandex.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://yandex.ru/support/yandex-360/customers/mail/ru/reg
- group: commercial
  title: ''
  type: Pricing
  url: https://360.yandex.com/premium-plans/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yandex.com/legal/privacy/
- group: other
  href: https://artifacts.apis.io/yandex-mail/privacy/yandex-mail-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yandex-mail-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: Docs page https://360.yandex.com/mail/ redirects to a captcha challenge, preventing access to API documentation.
  evidence:
  - status: 302
    url: https://360.yandex.com/mail/
  reason: partner-login
  state: gated
created: '2026-10-28'
description: Yandex Mail is a free email service provided by Yandex, a Russian internet company. It offers personal and business email accounts with robust spam protection, security features, and integration with Yandex 360 suite. Users can access mail via web, mobile apps for iOS and Android, and desktop clients. The service includes customizable filters, forwarding, and a clean interface without ads. Yandex Mail supports corporate mailboxes, premium plans, and integrates with other Yandex services like Disk, Calendar, and Docs.
image: https://avatars.mds.yandex.net/get-bunker/118781/920adcaa2282314c641053958fd5140b170779aa/orig
layout: provider
modified: '2026-10-28'
name: Yandex Mail
nav: Providers
network: true
overview: 'Yandex Mail is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Communications, Cloud, and Productivity.


  Yandex Mail''s developer surface includes documentation, engineering blog, support, pricing, and 11 more developer resources.'
plans:
- name: Yandex Mail Plans Pricing
  plan_count: 4
  slug: yandex-mail-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 21.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.08
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yandex-mail/yandex-mail-2026-11-03T150325.png
security:
- kind: domain-security
  name: Yandex Mail Domain Security
  slug: yandex-mail-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yandex Mail Vulnerability Disclosure
  slug: yandex-mail-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: yandex-mail
tags:
- Company
- Email
- Communications
- Cloud
- Productivity
- Russian
website: https://mail.yandex.com/
---
