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
api_count: 1
apis:
- description: PodMule provides API endpoints for podcast creation and management, documented on the Guides page.
  name: PodMule API
  slug: podmule-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/podmule-com/well-known/podmule-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podmule-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/podmule-com/hosts/podmule-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podmule-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/podmule-com/vendors/podmule-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podmule-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/podmule-com/security/podmule-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podmule-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podmule.com/
- group: docs
  title: ''
  type: Documentation
  url: https://podmule.com/articles
- group: start
  title: ''
  type: GettingStarted
  url: https://podmule.com/articles
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://podmule.com/#privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://podmule.com/#terms
coverage:
  checked: '2026-11-21'
  detail: Guides page provides only HTML documentation without a machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract.
  evidence:
  - status: 200
    url: https://podmule.com/articles
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PodMule provides a comprehensive platform that bridges the gap between finished editing and full publication. It offers automated transcription, show notes, chapter creation, searchable libraries, and publishing tools all under one roof, enabling creators to launch podcasts and audio content quickly and efficiently. The service aims to simplify the workflow from edit completion to live promotion, supporting seamless distribution and audience engagement.
image: https://podmule.com/shots/hero.png
layout: provider
modified: '2026-11-21'
name: PodMule
nav: Providers
network: true
overview: 'PodMule is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Publishing, Audio, Automation, and Platform.


  PodMule''s developer surface includes documentation, getting-started guide, and 7 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PodMule Domain Security
  slug: podmule-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: podmule-com
tags:
- Podcasts
- Publishing
- Audio
- Automation
- Platform
website: https://podmule.com/
---
