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
  href: https://artifacts.apis.io/guest-pictures-com/llms/guest-pictures-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guest-pictures-com-llms.txt
- group: other
  href: https://artifacts.apis.io/guest-pictures-com/hosts/guest-pictures-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guest-pictures-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/guest-pictures-com/vendors/guest-pictures-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guest-pictures-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guest-pictures.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guest-pictures.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://guest-pictures.com/blog
- group: auth
  href: https://artifacts.apis.io/guest-pictures-com/security/guest-pictures-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guest-pictures-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guest-pictures.com/
coverage:
  checked: '2026-11-11'
  detail: No public API contract discovered; only a POST-only MCP endpoint returned 405 Method Not Allowed.
  evidence:
  - status: 405
    url: https://guest-pictures.com/mcp
  reason: tenant-only
  state: none
created: '2026-11-10'
description: Guest Pictures is a platform for collecting and sharing event photos and videos via QR codes. It allows guests to upload photos and videos directly from their phones without needing an app, offers a digital photo booth, video guestbook, and gallery browsing. The service is free to start with optional paid upgrades for unlimited photos. It targets weddings, parties, and other events, providing a simple, app‑free experience for hosts and guests alike.
image: https://guest-pictures.com/assets/og/guest-pictures.jpg
layout: provider
modified: '2026-11-10'
name: Guest Pictures
nav: Providers
network: true
overview: 'Guest Pictures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photo Sharing, Event, QR Codes, and Guest Experience.


  Guest Pictures'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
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
screenshot: https://apis.io/screenshots/guest-pictures-com/guest-pictures-com-2026-12-08T213542.png
security:
- kind: domain-security
  name: Guest Pictures Domain Security
  slug: guest-pictures-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guest-pictures-com
tags:
- Company
- Photo Sharing
- Event
- QR Codes
- Guest Experience
website: https://guest-pictures.com/
---
