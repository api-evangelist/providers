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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gradients-studio/llms/gradients-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gradients-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/gradients-studio/well-known/gradients-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gradients-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/gradients-studio/hosts/gradients-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gradients-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/gradients-studio/vendors/gradients-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gradients-studio-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gradients.studio/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gradients.studio/privacy
- group: auth
  href: https://artifacts.apis.io/gradients-studio/security/gradients-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gradients-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gradients.studio/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any discovered host.
  evidence:
  - status: 0
    url: https://api.gradients.studio/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gradients Studio is a web‑based design tool that lets users create mesh gradient backgrounds and launch‑film style videos directly in the browser. It offers free usage with limited exports and a Pro tier with 4K60 video, unlimited exports, and additional effects. The service integrates with ChatGPT plugins and provides downloadable assets for web and design projects.
image: https://www.gradients.studio/landing/og.jpg
layout: provider
modified: '2026-11-10'
name: Gradients Studio
nav: Providers
network: true
overview: Gradients Studio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Graphics, Web App, Video, and Gradient.
random_paper: 30
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.28
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Gradients Studio Domain Security
  slug: gradients-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gradients-studio
tags:
- Design
- Graphics
- Web App
- Video
- Gradient
website: https://gradients.studio/
---
