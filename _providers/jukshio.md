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
  href: https://artifacts.apis.io/jukshio/hosts/jukshio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jukshio-hosts.yml
- group: other
  href: https://artifacts.apis.io/jukshio/vendors/jukshio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jukshio-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.jukshio.com/blog/dfraud
- group: auth
  href: https://artifacts.apis.io/jukshio/security/jukshio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jukshio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jukshio.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jukshio.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.jukshio.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jukshio.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.jukshio.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jukshio.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/jukshio/privacy/jukshio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jukshio-privacy-policy.yml
coverage:
  checked: '2026-10-18'
  detail: No machine‑readable API specification was found on the company’s website.
  evidence:
  - status: 200
    url: https://jukshio.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-17'
description: Jukshio provides AI‑driven identity verification and KYC automation solutions for enterprises. Their platform offers a suite of tools including KYC++, DFraud, video KYC, attendance management, and enterprise access, all designed to secure data, reduce fraud, and optimize AI model performance. Jukshio emphasizes sovereign AI, data ownership, and zero‑hallucination technology, catering to BFSI and other regulated industries.
image: https://cdn.prod.website-files.com/64ce07669d9dd1b58827b206/68ad5990ef124251013741a0_Jukshio-LinkedIn-og-image.jpg
layout: provider
modified: '2026-10-17'
name: Jukshio
nav: Providers
network: true
overview: 'Jukshio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Identity Verification, KYC, and Enterprise.


  Jukshio''s developer surface includes engineering blog, documentation, getting-started guide, pricing, support, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jukshio/jukshio-2026-11-03T134240.png
security:
- kind: domain-security
  name: Jukshio Domain Security
  slug: jukshio-domain-security
  summary_line: DNSSEC · DMARC
slug: jukshio
tags:
- Company
- Artificial Intelligence
- Identity Verification
- KYC
- Enterprise
website: https://jukshio.com/
---
