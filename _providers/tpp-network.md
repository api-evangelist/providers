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
  href: https://artifacts.apis.io/tpp-network/hosts/tpp-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tpp-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/tpp-network/vendors/tpp-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tpp-network-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tpp-network/security/tpp-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tpp-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tppgroup.co
- group: company
  title: ''
  type: Blog
  url: https://tppgroup.co/news
coverage:
  checked: '2026-10-21'
  detail: The developer portal pages load content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://tppgroup.co/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: TPP Group is a media intelligence company that creates and scales Arabic content, helping brands make data‑driven marketing investments. It operates as a house of brands for Arabic media, offering analytics, audience insights, and content production services to enable advertisers to reach Arabic‑speaking audiences effectively across digital platforms.
image: https://tppgroup.co/android-chrome-512x512.png?v=2
layout: provider
modified: '2026-10-21'
name: TPP GROUP INC.
nav: Providers
network: true
overview: 'TPP GROUP INC. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Intelligence, Arabic, and Marketing.


  TPP GROUP INC.''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tpp-network/tpp-network-2026-11-03T144935.png
security:
- kind: domain-security
  name: TPP GROUP INC. Domain Security
  slug: tpp-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tpp-network
tags:
- Company
- Media
- Intelligence
- Arabic
- Marketing
- Media Intelligence
- Arabic Content
- Advertising
- Audience Analytics
- Podcasts
- Content Production
website: https://tppgroup.co
---
