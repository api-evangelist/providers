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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/favowe-com/llms/favowe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/favowe-com-llms.txt
- group: other
  href: https://artifacts.apis.io/favowe-com/hosts/favowe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/favowe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/favowe-com/vendors/favowe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/favowe-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://favowe.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://favowe.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://favowe.com/login
- group: auth
  href: https://artifacts.apis.io/favowe-com/security/favowe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/favowe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://favowe.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://favowe.com/
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: favowe is a web application that provides a whiteboard for bookmarks, documents, PDFs, images, markdown and HTML. Users can save, organize, and quickly find their collections on a calm, unified board. The service runs entirely in the browser, offering fast access to saved content and seamless integration with links, making personal knowledge management simple and efficient.
image: https://favowe.com/assets/og-image.png
layout: provider
modified: '2026-11-07'
name: favowe
nav: Providers
network: true
overview: favowe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bookmark Manager, Visual board, and Browser Extension.
random_paper: 12
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 9.5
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
  name: favowe Domain Security
  slug: favowe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: favowe-com
tags:
- Bookmark Manager
- Visual board
- Browser Extension
website: https://favowe.com/
---
