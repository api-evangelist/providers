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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tokelements-com/plans/tokelements-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tokelements-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tokelements-com/conformance/tokelements-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tokelements-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tokelements-com/llms/tokelements-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tokelements-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tokelements-com/well-known/tokelements-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tokelements-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tokelements-com/hosts/tokelements-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tokelements-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tokelements-com/vendors/tokelements-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tokelements-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tokelements.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tokelements.com/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://tokelements.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://tokelements.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tokelements
- group: auth
  href: https://artifacts.apis.io/tokelements-com/security/tokelements-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tokelements-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tokelements.com/
coverage:
  checked: '2026-11-26'
  detail: Documentation page provides HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://tokelements.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TokElements provides live overlay widgets for TikTok LIVE creators, enabling real‑time visual alerts, goals, leaderboards and custom widgets that react to gifts, follows, likes and chat events. Users can customize overlays via a web‑based editor and integrate them into OBS or other streaming software without needing to share TikTok passwords.
image: https://tokelements.com/logo.png
layout: provider
modified: '2026-11-26'
name: TokElements
nav: Providers
network: true
overview: 'TokElements is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Live Streaming, TikTok, Overlays, Widgets, and OBS Integration.


  TokElements'' developer surface includes documentation and 12 more developer resources.'
plans:
- name: TokElements Plans Pricing
  plan_count: 3
  slug: tokelements-com-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TokElements Domain Security
  slug: tokelements-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tokelements-com
tags:
- Live Streaming
- TikTok
- Overlays
- Widgets
- OBS Integration
- Company
website: https://tokelements.com/
---
