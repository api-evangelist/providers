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
  href: https://artifacts.apis.io/thinkreview-dev/llms/thinkreview-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thinkreview-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/thinkreview-dev/well-known/thinkreview-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thinkreview-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/thinkreview-dev/hosts/thinkreview-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thinkreview-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/thinkreview-dev/vendors/thinkreview-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thinkreview-dev-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thinkode
- group: auth
  href: https://artifacts.apis.io/thinkreview-dev/security/thinkreview-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thinkreview-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinkreview.dev/
- group: company
  title: ''
  type: Blog
  url: https://thinkreview.dev/blog
- group: docs
  title: ''
  type: Documentation
  url: https://thinkreview.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://thinkreview.dev/pricing.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://thinkreview.dev/release-notes
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thinkreview.dev/privacy-policy
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite public documentation.
  evidence:
  - status: 404
    url: https://api.thinkreview.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: ThinkReview provides AI‑powered code review and pull‑request assistance directly in the developer’s IDE or browser. The service offers customizable review rules, integration with major version‑control platforms, and supports both cloud‑hosted and self‑hosted Ollama models. It includes an Enterprise Gateway for private deployments and a browser extension available for Chrome, Firefox, and Edge. The platform emphasizes data privacy, with options to delete conversation history and retain data only as needed.
image: https://thinkreview.dev/media/ThinkReview-og-1200x630.png
layout: provider
modified: '2026-11-26'
name: ThinkReview
nav: Providers
network: true
overview: 'ThinkReview is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Code Review, Developer Tools, Privacy-Focused, and Integration.


  ThinkReview''s developer surface includes engineering blog, documentation, pricing, release notes, and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 13.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.22
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: ThinkReview Domain Security
  slug: thinkreview-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thinkreview-dev
tags:
- Artificial Intelligence
- Code Review
- Developer Tools
- Privacy-Focused
- Integration
website: https://thinkreview.dev/
---
