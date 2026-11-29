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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Email address provisioning and management API for custom .rw domains.
  name: Shaka Email API
  slug: shaka-email-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/shaka-rw/llms/shaka-rw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shaka-rw-llms.txt
- group: agent
  href: https://artifacts.apis.io/shaka-rw/well-known/shaka-rw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shaka-rw-well-known.yml
- group: other
  href: https://artifacts.apis.io/shaka-rw/hosts/shaka-rw-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shaka-rw-hosts.yml
- group: other
  href: https://artifacts.apis.io/shaka-rw/vendors/shaka-rw-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shaka-rw-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shaka-rw/security/shaka-rw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shaka-rw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shaka.rw/
- group: docs
  title: ''
  type: Documentation
  url: https://shaka.rw/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://shaka.rw/signup?plan=monthly
- group: commercial
  title: ''
  type: Pricing
  url: https://shaka.rw/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shaka.rw/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shaka.rw/privacy
- group: operate
  title: ''
  type: Support
  url: https://shaka.rw/contact
- group: company
  title: ''
  type: About
  url: https://shaka.rw/about
created: '2026-11-24'
description: Shaka provides company‑branded email addresses on custom .rw domains, enabling Rwandan businesses to centralise communications, team chat, forwarding and simple admin in one inbox. The service offers mobile‑money payment, multilingual support (EN, FR, RW) and integrates with popular tools, targeting SMEs and larger organisations across Rwanda.
image: https://shaka.rw/og.png
layout: provider
modified: '2026-11-24'
name: Shaka
nav: Providers
network: true
overview: 'Shaka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Rwanda, Software-as-a-Service, Communications, and Small Business.


  Shaka''s developer surface includes documentation, getting-started guide, pricing, support, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 17.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shaka Domain Security
  slug: shaka-rw-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shaka-rw
tags:
- Email
- Rwanda
- Software-as-a-Service
- Communications
- Small Business
website: https://shaka.rw/
---
