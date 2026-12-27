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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/feedhipppo-com/well-known/feedhipppo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedhipppo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedhipppo-com/hosts/feedhipppo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedhipppo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedhipppo-com/vendors/feedhipppo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedhipppo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedhipppo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://feedhipppo.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedhipppo.com/privacy
- group: start
  title: ''
  type: Login
  url: https://feedhipppo.com/login
- group: auth
  href: https://artifacts.apis.io/feedhipppo-com/security/feedhipppo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedhipppo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedhipppo.com/
- group: other
  title: ''
  type: Image
  url: https://feedhipppo.com/favicon.ico
coverage:
  checked: '2026-11-07'
  detail: No public developer documentation or API contract was found on the provider's site.
  evidence:
  - status: 200
    url: https://feedhipppo.com/
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: Hipppo is a visual inspiration library that lets users save, organize, and retrieve design assets such as images, videos, UI elements, and website screenshots. The platform offers a Chrome extension, Figma plugin, and mobile shortcuts, enabling seamless capture from any source. Users can create collections, tag items, and share libraries with AI agents that can generate designs based on saved inspiration. Hipppo emphasizes privacy, with no password storage and magic‑link authentication, and provides robust support and documentation for developers integrating its API.
image: https://feedhipppo.com/opengraph-image.png
layout: provider
modified: '2026-11-07'
name: Hipppo
nav: Providers
network: true
overview: 'Hipppo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Design, Visual, Library, and Artificial Intelligence.


  Hipppo''s developer surface includes support and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 18.4
      score: 11.7
      weight: 0.15
    base: 7.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hipppo Domain Security
  slug: feedhipppo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feedhipppo-com
tags:
- Design
- Visual
- Library
- Artificial Intelligence
website: https://feedhipppo.com/
---
