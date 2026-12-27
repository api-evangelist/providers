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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/upgraded/plans/upgraded-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upgraded-plans-pricing.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getupgraded.com/
- group: design
  href: https://artifacts.apis.io/upgraded/lifecycle/upgraded-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upgraded-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/upgraded/hosts/upgraded-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/upgraded-hosts.yml
- group: build
  href: https://artifacts.apis.io/upgraded/integrations/upgraded-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/upgraded-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/upgraded/vendors/upgraded-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/upgraded-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://getupgraded.com/
- group: auth
  href: https://artifacts.apis.io/upgraded/security/upgraded-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upgraded-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://getupgraded.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getupgraded.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getupgraded.com/terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://customer.getupgraded.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getupgraded
- group: company
  title: ''
  type: About
  url: https://getupgraded.com/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getupgraded.com/privacy-policy/
coverage:
  checked: '2026-12-24'
  detail: Upgraded is a consumer MacBook/iPad financing-and-upgrade program sold through Apple Premier Partner stores; its site, help page and customer portal publish no API, docs or developer program, and the portal states the company is winding down.
  evidence:
  - status: 200
    url: https://getupgraded.com/
  - status: 200
    url: https://customer.getupgraded.com/
  - status: 404
    url: https://getupgraded.com/developers/
  - status: 404
    url: https://getupgraded.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Upgraded (Upgraded Technologies Inc) runs the MacBook Upgrade Program, a consumer service that lets people buy a new MacBook or iPad through Apple Premier Partner stores with Affirm financing spread over 36 months, AppleCare+ included, and the option to trade the device in for a new one after 24 payments, with returned devices wiped and resold into the circular economy. Upgraded is backed by Y Combinator. It publishes no API or developer program, and its customer portal states that the company is winding down and getupgraded.com is closing.
image: https://getupgraded.com/images/2024/05/Ad-Landscape-%E2%80%93-MacBook.png
layout: provider
modified: '2026-12-24'
name: Upgraded
nav: Providers
network: true
overview: 'Upgraded is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Device Financing, Circular Economy, and Apple.


  Upgraded''s developer surface includes support and 14 more developer resources.'
plans:
- name: Upgraded Plans Pricing
  plan_count: 2
  slug: upgraded-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Upgraded Rate Limits
  slug: upgraded-rate-limits
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.07
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upgraded Domain Security
  slug: upgraded-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upgraded
tags:
- Company
- Consumer Electronics
- Device Financing
- Circular Economy
- Apple
- Upgrade Program
- Y Combinator
website: https://getupgraded.com/
---
