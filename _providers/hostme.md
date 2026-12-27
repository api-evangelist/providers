---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hostme/plans/hostme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostme-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hostme/changelog/hostme-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hostme-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hostmeapp.com/security
- group: agent
  href: https://artifacts.apis.io/hostme/llms/hostme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hostme-llms.txt
- group: agent
  href: https://artifacts.apis.io/hostme/well-known/hostme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hostme-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.hostmeapp.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hostmeapp.com/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hostmeapp.com/whats-new
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HostMeApp
- group: auth
  href: https://artifacts.apis.io/hostme/security/hostme-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hostme-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hostme/security/hostme-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hostme-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/hostme/hosts/hostme-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hostme-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hostme/security/hostme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hostmeapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hostmeapp.com
- group: company
  title: ''
  type: Blog
  url: https://www.hostmeapp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hostmeapp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hostmeapp.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hostmeapp.com/privacy-policy
created: '2026-12-03'
description: Hostme provides a platform for restaurants and hospitality businesses to manage reservations, guest communications, and table management through a cloud‑based solution. The service offers APIs that enable integration with booking engines, point‑of‑sale systems, and custom front‑ends, allowing developers to create seamless reservation experiences, automate guest notifications, and retrieve real‑time availability data. Hostme aims to streamline operations, improve customer engagement, and support data‑driven decision making for venues of all sizes.
image: https://www.hostmeapp.com/og/index.png
layout: provider
modified: '2026-12-03'
name: Hostme
nav: Providers
network: true
overview: 'Hostme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Reservations, Hospitality, Platform, and Table Management.


  Hostme''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Hostme Plans Pricing
  plan_count: 3
  slug: hostme-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 26.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 28.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hostme/hostme-2026-12-08T215110.png
security:
- kind: domain-security
  name: Hostme Domain Security
  slug: hostme-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hostme Vulnerability Disclosure
  slug: hostme-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Hostme Trust Center
  slug: hostme-trust-center
  summary_line: ISO 27001, ISO 27018, GDPR
slug: hostme
tags:
- Restaurant
- Reservations
- Hospitality
- Platform
- Table Management
- Guest CRM
- Marketing Campaigns
- AI Host
- Online Ordering
- Analytics
- Waitlist
website: https://www.hostmeapp.com
---
