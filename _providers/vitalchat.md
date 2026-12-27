---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Device integration API for Vitalchat in-room virtual care devices, documented only through the official client libraries in the vitalchat GitHub org (vitalchat-node, npm package "vitalchat" 2.0.11). T
  name: Vitalchat Integration API
  slug: vitalchat-integration-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/vitalchat/conventions/vitalchat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vitalchat-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vitalchat/authentication/vitalchat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vitalchat-authentication.yml
- group: agent
  href: https://artifacts.apis.io/vitalchat/llms/vitalchat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitalchat-llms.txt
- group: other
  href: https://artifacts.apis.io/vitalchat/hosts/vitalchat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vitalchat-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitalchat/vendors/vitalchat-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vitalchat-vendors.yml
- group: build
  href: https://artifacts.apis.io/vitalchat/packages/vitalchat-packages.yml
  title: ''
  type: SDKs
  url: packages/vitalchat-packages.yml
- group: build
  href: https://artifacts.apis.io/vitalchat/packages/vitalchat-packages.yml
  title: ''
  type: Packages
  url: packages/vitalchat-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.sales-ai.vitalchat.com/
- group: auth
  href: https://artifacts.apis.io/vitalchat/security/vitalchat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vitalchat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vitalchat/security/vitalchat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitalchat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vitalchat.com/
- group: company
  title: ''
  type: About
  url: https://www.vitalchat.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.vitalchat.com/blog
- group: company
  title: ''
  type: News
  url: https://www.vitalchat.com/news-press
- group: operate
  title: ''
  type: Support
  url: https://www.vitalchat.com/contact-us
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vitalchat.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vitalchat.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitalchat.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vitalchat/
created: '2026-12-24'
description: Vitalchat is a unified virtual nursing and virtual care platform for hospitals and health systems. Built on real-time audio and video, it powers virtual nursing, virtual sitter and tele-ICU programs from a single in-room device, works with existing hardware environments, and is positioned as an open, modular, software-led clinical intelligence platform for clinicians and hospital IT teams. Customers named on its site include University Hospitals, North Mississippi Health Services and Benson Hospital. No public developer API or documentation is published on its website.
image: https://cdn.prod.website-files.com/69d3bc0212b13f1df8bfecfb/6a0377f07472b8d489543c62_4%20(1).png
layout: provider
modified: '2026-12-24'
name: Vitalchat
nav: Providers
network: true
overview: 'Vitalchat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Virtual Nursing, Telehealth, and Tele-ICU.


  Vitalchat''s developer surface includes authentication, documentation, engineering blog, product news, support, and 14 more developer resources.'
plans:
- name: Vitalchat Plans Pricing
  plan_count: 0
  slug: vitalchat-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Vitalchat Rate Limits
  slug: vitalchat-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 20.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vitalchat Authentication
  slug: vitalchat-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vitalchat Domain Security
  slug: vitalchat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vitalchat Trust Center
  slug: vitalchat-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, FedRAMP
slug: vitalchat
tags:
- Company
- Healthcare
- Virtual Nursing
- Telehealth
- Tele-ICU
- Virtual Sitter
- Hospitals
- Video
website: https://www.vitalchat.com/
---
