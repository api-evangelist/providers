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
- description: Design inspiration platform API (documentation only, no machine-readable contract discovered).
  name: Tangent API
  slug: tangent-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tangent-directory/llms/tangent-directory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tangent-directory-llms.txt
- group: other
  href: https://artifacts.apis.io/tangent-directory/hosts/tangent-directory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tangent-directory-hosts.yml
- group: other
  href: https://artifacts.apis.io/tangent-directory/vendors/tangent-directory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tangent-directory-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://tangent.directory/patterns/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://tangent.directory/patterns/onboarding
- group: auth
  href: https://artifacts.apis.io/tangent-directory/security/tangent-directory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tangent-directory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tangent.directory/
- group: docs
  title: ''
  type: Documentation
  url: https://tangent.directory/info
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tangent.directory/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://tangent.directory/learn/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Tangent is a curated design inspiration platform that aggregates high‑quality UI components, visual assets, and design systems for designers and developers. The site showcases collections such as components, builds, visuals, utilities, and tools, and provides resources like grids, email templates, and branding examples. It serves as a hub for discovering design trends, sharing inspiration, and connecting with sponsors and partners in the digital craft community.
image: https://tangent.directory/opengraph-image
layout: provider
modified: '2026-11-26'
name: Tangent
nav: Providers
network: true
overview: 'Tangent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design, UI, Community, and Resources.


  Tangent''s developer surface includes pricing, getting-started guide, documentation, and 6 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.91
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tangent Domain Security
  slug: tangent-directory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tangent-directory
tags:
- Design
- UI
- Community
- Resources
website: https://tangent.directory/
---
