---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vestd provides equity management APIs as described in their pricing and documentation pages.
  name: Vestd API
  slug: vestd-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/vestd-com/plans/vestd-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vestd-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vestd.com/
- group: auth
  href: https://artifacts.apis.io/vestd-com/security/vestd-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vestd-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/vestd-com/llms/vestd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vestd-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vestd-com/well-known/vestd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vestd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vestd-com/hosts/vestd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vestd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vestd-com/vendors/vestd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vestd-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.vestd.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.vestd.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vestd.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.vestd.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.vestd.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vestd
- group: auth
  href: https://artifacts.apis.io/vestd-com/security/vestd-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vestd-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vestd-com/security/vestd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vestd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vestd-com/security/vestd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vestd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vestd.com/
coverage:
  checked: '2026-11-28'
  detail: Pricing page describes API but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.vestd.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vestd provides a share scheme and equity management platform for businesses, enabling cap table management, employee share schemes, and compliance with FCA regulations. The service supports founders, CEOs, CFOs, HR, legal teams, and advisors, offering tools for equity tracking, valuations, and automated reporting. Vestd is authorised and regulated by the Financial Conduct Authority, serving companies across the UK and Europe.
image: https://www.vestd.com/hubfs/vestd-platform-welcome-page.png
layout: provider
modified: '2026-11-27'
name: Vestd
nav: Providers
network: true
overview: 'Vestd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Equity, Cap Table, Compliance, and Software-as-a-Service.


  Vestd''s developer surface includes support, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Vestd Plans Pricing
  plan_count: 2
  slug: vestd-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 21.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vestd Domain Security
  slug: vestd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vestd Vulnerability Disclosure
  slug: vestd-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Vestd Trust Center
  slug: vestd-com-trust-center
  summary_line: ISO 27001, GDPR
slug: vestd-com
tags:
- Company
- Equity
- Cap Table
- Compliance
- Software-as-a-Service
- Fintech
website: https://vestd.com/
---
