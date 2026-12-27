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
  href: https://artifacts.apis.io/ruskmedia/llms/ruskmedia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruskmedia-llms.txt
- group: other
  href: https://artifacts.apis.io/ruskmedia/hosts/ruskmedia-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ruskmedia-hosts.yml
- group: other
  href: https://artifacts.apis.io/ruskmedia/vendors/ruskmedia-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ruskmedia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ruskmedia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruskmedia.com/privacy
- group: auth
  href: https://artifacts.apis.io/ruskmedia/security/ruskmedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruskmedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ruskmedia.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://ruskmedia.com
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Rusk Media Pvt Ltd is a global Gen‑Z entertainment company delivering original video content through its Alright! TV app, social platforms and partner OTTs. Based in Mumbai and with offices in the US and India, it offers a catalogue of 300+ titles across scripted, unscripted and vertical‑format shows, reaching over 50 million monthly viewers and 135 million social followers. The company partners with brands to embed native advertising within its shows and provides licensing and partnership opportunities across its media network.
image: https://ruskmedia.com/og-rusk-2026-11.jpg
layout: provider
modified: '2026-12-20'
name: Ruskmedia
nav: Providers
network: true
overview: Ruskmedia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Entertainment, Gen Z, Streaming, and Advertising.
random_paper: 5
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ruskmedia Domain Security
  slug: ruskmedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ruskmedia
tags:
- Media
- Entertainment
- Gen Z
- Streaming
- Advertising
website: https://ruskmedia.com
---
