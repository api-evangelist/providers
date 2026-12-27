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
- group: auth
  href: https://artifacts.apis.io/key/security/key-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/key-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://key.ai
- group: company
  title: ''
  type: Blog
  url: https://key.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://key.ai/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://key.ai/pricing
created: '2026-07-17'
description: Key AI is a professional networking platform that rebuilds business connection-making around AI and consent-based introductions. Its Kai AI agent surfaces the right people through warm paths in your existing network, while Handshake handles consent-first introductions (launching summer 2026). The platform also offers matched Opportunities (jobs, deals, and partnerships), branded Communities and directories for alumni groups and associations, event and calendar pre-matching, a searchable knowledge Library, and Connectors for Slack, WhatsApp, and LinkedIn. Founded by Google alumni behind the 35,000-member Xoogler community and backed by Felicis, Key AI is an end-user and community-operator product; as of July 2026 it publishes no public API, developer platform, or API documentation.
image: https://www.key.ai/assets/og/og-default.png?ogcb=20260606
layout: provider
modified: '2026-07-19'
name: Key
nav: Providers
network: true
overview: 'Key is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Professional Networking, Artificial Intelligence, Community, and Introductions.


  Key''s developer surface includes engineering blog, support, pricing, and 2 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.42
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/key/key-2026-07-25T223642.png
security:
- kind: domain-security
  name: Key Domain Security
  slug: key-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: key
tags:
- Company
- Professional Networking
- Artificial Intelligence
- Community
- Introductions
- Networking
- B2B SaaS
website: https://key.ai
---
