---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: ScreenVerb provides AI‑enhanced screenshot capabilities via its application; the API surface is documented but no machine‑readable contract was found.
  name: ScreenVerb API
  slug: screenverb-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/screenverb-com/plans/screenverb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenverb-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/screenverb-com/changelog/screenverb-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/screenverb-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/screenverb-com/llms/screenverb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenverb-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenverb-com/well-known/screenverb-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screenverb-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/screenverb-com/hosts/screenverb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenverb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenverb-com/vendors/screenverb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenverb-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/screenverb-com/security/screenverb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenverb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenverb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screenverb.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://screenverb.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://screenverb.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenverb.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenverb.com/terms
- group: operate
  title: ''
  type: Support
  url: https://screenverb.com/contact
coverage:
  checked: '2026-11-24'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.screenverb.com/openapi.json
  - status: 401
    url: https://static.screenverb.com/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScreenVerb is an AI‑enhanced screenshot application for macOS and iOS that lets users capture, annotate, and share screen content instantly. Built around on‑device AI, it offers features like automatic text extraction, image editing, tagging, and cloud‑sync without sending data to external servers. Users can purchase a one‑time license for Mac or subscribe for iOS, with a free tier that provides basic capture capabilities.
image: https://screenverb.com/og-image.png
layout: provider
modified: '2026-11-23'
name: ScreenVerb
nav: Providers
network: true
overview: 'ScreenVerb is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Screenshots, macOS, iOS, and Productivity.


  ScreenVerb''s developer surface includes changelog, documentation, pricing, engineering blog, support, and 9 more developer resources.'
plans:
- name: ScreenVerb Plans Pricing
  plan_count: 6
  slug: screenverb-com-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScreenVerb Domain Security
  slug: screenverb-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: screenverb-com
tags:
- Artificial Intelligence
- Screenshots
- macOS
- iOS
- Productivity
website: https://screenverb.com/
---
