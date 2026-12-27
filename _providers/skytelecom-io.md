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
- group: agent
  href: https://artifacts.apis.io/skytelecom-io/llms/skytelecom-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skytelecom-io-llms.txt
- group: other
  href: https://artifacts.apis.io/skytelecom-io/hosts/skytelecom-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skytelecom-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/skytelecom-io/vendors/skytelecom-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skytelecom-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skytelecom.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skytelecom.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skytelecom.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://skytelecom.io/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://skytelecom.io/developers/webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://skytelecom.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://skytelecom.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://skytelecom.io/blog/getting-started-with-sky-telecom
- group: auth
  href: https://artifacts.apis.io/skytelecom-io/security/skytelecom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skytelecom-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skytelecom.io
- group: docs
  title: ''
  type: Documentation
  url: https://skytelecom.io/developers/docs
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://skytelecom.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Skytelecom provides secure, fast SMS messaging and VoIP calling solutions for businesses worldwide. Their scalable APIs enable high‑delivery, low‑latency communication, offering global SMS, voice calls, and messaging services with robust security and compliance features.
image: https://skytelecom.io/og.png
layout: provider
modified: '2026-11-22'
name: Skytelecom
nav: Providers
network: true
overview: 'Skytelecom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, VoIP, Telecommunications, and Messaging.


  Skytelecom''s developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 20.4
      score: 10.2
      weight: 0.15
    base: 19.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 46.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skytelecom Domain Security
  slug: skytelecom-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skytelecom-io
tags:
- SMS
- VoIP
- Telecommunications
- Messaging
website: https://skytelecom.io
---
