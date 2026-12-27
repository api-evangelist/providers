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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/gettimen-com/well-known/gettimen-com-gettimen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gettimen-com-gettimen-security.txt
- group: commercial
  href: https://artifacts.apis.io/gettimen-com/plans/gettimen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gettimen-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.gettimen.com/security
- group: auth
  href: https://artifacts.apis.io/gettimen-com/well-known/gettimen-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gettimen-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/gettimen-com/well-known/gettimen-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gettimen-com-security.txt
- group: agent
  href: https://artifacts.apis.io/gettimen-com/well-known/gettimen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gettimen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gettimen-com/hosts/gettimen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gettimen-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gettimen.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.gettimen.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.gettimen.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gettimen.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gettimen.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.gettimen.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/breezepm/
- group: auth
  href: https://artifacts.apis.io/gettimen-com/security/gettimen-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gettimen-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gettimen-com/security/gettimen-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gettimen-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gettimen-com/security/gettimen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gettimen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gettimen.com/
coverage:
  checked: '2026-11-10'
  detail: Provider docs are JavaScript‑rendered pages with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.gettimen.com/time-tracking-software-for-developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Timen provides free time tracking software for teams, enabling users to track work without busywork, associate time entries with projects and clients, and generate reports and invoices. The platform focuses on simplicity and collaboration, offering features like a timer, calendar view, and integrations for streamlined workflow management across organizations.
image: https://www.gettimen.com/timen.png
layout: provider
modified: '2026-11-10'
name: Timen
nav: Providers
network: true
overview: 'Timen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Software-as-a-Service, Collaboration, Productivity, and Team.


  Timen''s developer surface includes support, pricing, and 16 more developer resources.'
plans:
- name: Timen Plans Pricing
  plan_count: 1
  slug: gettimen-com-plans-pricing
random_paper: 25
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 21.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 24.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gettimen-com/gettimen-com-2026-12-08T212228.png
security:
- kind: domain-security
  name: Timen Domain Security
  slug: gettimen-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Timen Vulnerability Disclosure
  slug: gettimen-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Timen Trust Center
  slug: gettimen-com-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: gettimen-com
tags:
- Time Tracking
- Software-as-a-Service
- Collaboration
- Productivity
- Team
website: https://gettimen.com/
---
