---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 1
apis:
- description: Programmatic access to Efflux asset-intelligence data — export, download, and share the assets, scans, and attributions Efflux collects. The API host is live but access-gated (early access / waitlist)
  name: Efflux API
  slug: efflux-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/efflux-systems/security/efflux-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/efflux-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://effluxsystems.com
- group: start
  title: ''
  type: SignUp
  url: https://efflux.io/waitlist
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://efflux.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://efflux.io/contact
- group: agent
  href: https://artifacts.apis.io/efflux-systems/llms/efflux-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/efflux-systems-llms.txt
- group: other
  href: https://artifacts.apis.io/efflux-systems/privacy/efflux-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/efflux-systems-privacy-policy.yml
created: '2026-07-17'
description: 'Efflux (Efflux Systems, Inc.) is a Baltimore, Maryland cybersecurity company founded in 2014 that operates a near real-time asset intelligence and attack-surface platform. Efflux delivers fresh intelligence about the assets of organizations, networks, and services — offered as a one-time Asset Map, scheduled monitoring, or on-demand custom scanning. Its differentiator is radical transparency: rather than opaque risk scores and surface-level abstractions, Efflux records and exposes every scan it runs, every asset it discovers, and every attribution it makes, so teams can see what was found, how it was discovered, and why it matters — raw information and formatted insights side by side. Data is accessible via export, download, share, and a programmatic API. The company is backed by 500 Global, Granite Hill Capital Partners, TEDCO, and Three Tree Ventures, and is currently in early access with a public waitlist.'
image: https://effluxsystems.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Efflux Systems
nav: Providers
network: true
overview: 'Efflux Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Attack Surface Management, and Asset Intelligence.


  Efflux Systems'' developer surface includes signup flow, support, and 5 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/efflux-systems/efflux-systems-2026-07-25T212942.png
security:
- kind: domain-security
  name: Efflux Systems Domain Security
  slug: efflux-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: efflux-systems
tags:
- Company
- Security
- Cybersecurity
- Attack Surface Management
- Asset Intelligence
- Asset Discovery
- Threat Intelligence
- Vulnerability Management
website: https://effluxsystems.com
---
