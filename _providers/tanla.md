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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tanla/hosts/tanla-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tanla-hosts.yml
- group: other
  href: https://artifacts.apis.io/tanla/vendors/tanla-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tanla-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tanla.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tanla.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.tanla.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.tanla.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.tanla.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://tanla.com/newsroom/tanla-solutions-announces-onboarding-of-three-new-independent-directors
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tanla
- group: auth
  href: https://artifacts.apis.io/tanla/security/tanla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tanla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tanla.com
- group: commercial
  href: https://artifacts.apis.io/tanla/terms/tanla-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tanla-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tanla/privacy/tanla-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tanla-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tanla/eligibility/tanla-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tanla-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tanla/ai-preferences/tanla-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tanla-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tanla/data-license/tanla-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tanla-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: The Tanla website provides API information only via JavaScript‑rendered pages with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.tanla.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Tanla Platforms Limited provides a unified communications platform that integrates messaging, voice, email, and digital engagement services through a single API. Leveraging blockchain-based smart routing and end‑to‑end encryption, Tanla enables enterprises to deliver secure, scalable, and intelligent interactions across channels such as SMS, WhatsApp, RCS, email, and voice. The platform offers products like User.ai, Anti‑Spam, Anti‑Scam, Data Privacy, Enterprise‑AI, and Wise Albert, targeting industries from banking to e‑commerce, aiming to simplify digital communication workflows and enhance user experiences.
image: https://cdn.prod.website-files.com/65a4d6e71551dd4dd97a2ac6/65cc5b8916cba6d19f22b779_Rectangle%2067.png
layout: provider
modified: '2026-10-03'
name: Tanla
nav: Providers
network: true
overview: 'Tanla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, Messaging, and Platform.


  Tanla''s developer surface includes engineering blog, getting-started guide, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 42.9
    operational_transparency: 4.8
  previous_composite: 13.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tanla/tanla-2026-10-11T130644.png
security:
- kind: domain-security
  name: Tanla Domain Security
  slug: tanla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tanla
tags:
- Company
- Communications
- Messaging
- Platform
website: https://www.tanla.com
---
