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
api_count: 1
apis:
- description: API reference not publicly documented; no machine-readable contract discovered.
  name: Blue API
  slug: blue-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/blue/hosts/blue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blue-hosts.yml
- group: auth
  href: https://artifacts.apis.io/blue/security/blue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyblue.com/
- group: docs
  title: ''
  type: Documentation
  url: https://heyblue.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyblue.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyblue.com/privacy
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's hosts despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://heyblue.com/openapi.json
  - status: 302
    url: https://app.heyblue.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Blue is a mobile AI assistant that acts as a chief of staff, providing voice-driven context-aware assistance without ads. Built on a security‑hardened version of Android, it integrates with Google Play and offers privacy‑focused features. The platform emphasizes accurate dictation, contextual understanding, and seamless app usage, positioning itself as a personal productivity companion.
image: https://heyblue.com/assets/brand/og-blue-phone-2026-11.jpg
layout: provider
modified: '2026-12-10'
name: Blue
nav: Providers
network: true
overview: 'Blue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Mobile, Assistant, and Productivity.


  Blue''s developer surface includes documentation and 5 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blue Domain Security
  slug: blue-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blue
tags:
- Company
- Artificial Intelligence
- Mobile
- Assistant
- Productivity
website: https://heyblue.com/
---
