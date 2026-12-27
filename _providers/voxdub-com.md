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
  href: https://artifacts.apis.io/voxdub-com/llms/voxdub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voxdub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/voxdub-com/hosts/voxdub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voxdub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/voxdub-com/vendors/voxdub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voxdub-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voxdub.com/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voxdub.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/VoxdubLab/VoxdubDesktop/releases/latest/download/Voxdub-mac-x64.dmg
- group: auth
  href: https://artifacts.apis.io/voxdub-com/security/voxdub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voxdub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voxdub.com/
- group: company
  title: ''
  type: Blog
  url: https://voxdub.com/blog
- group: operate
  title: ''
  type: Support
  url: https://voxdub.com/support
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: error
    url: https://api.voxdub.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Voxdub provides an online rhythm‑track and dubbing software platform for translators, voice actors and studios. Launched in 2023, the service offers tools for video dubbing, automatic rhythm‑track generation, format conversion, compression and subtitle creation. It emphasizes ethical data handling, professional‑grade quality, and an intuitive interface for both hobbyists and professionals. Voxdub supports multiple languages, integrates cloud‑based collaboration, and targets the growing market for localized video content.
image: https://voxdub.com/og-image.jpg
layout: provider
modified: '2026-11-28'
name: Voxdub
nav: Providers
network: true
overview: 'Voxdub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Audio, Video, Localization, Dubbing, and Software-as-a-Service.


  Voxdub''s developer surface includes changelog, engineering blog, support, and 7 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.5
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
security:
- kind: domain-security
  name: Voxdub Domain Security
  slug: voxdub-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voxdub-com
tags:
- Audio
- Video
- Localization
- Dubbing
- Software-as-a-Service
website: https://voxdub.com/
---
