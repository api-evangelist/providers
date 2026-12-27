---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Blur Background provides a free on-device AI-powered background blur tool with adjustable aperture and bokeh shapes.
  name: Blur Background API
  slug: blur-background-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/blur-background-com/plans/blur-background-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blur-background-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/blur-background-com/llms/blur-background-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blur-background-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/blur-background-com/well-known/blur-background-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blur-background-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/blur-background-com/hosts/blur-background-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blur-background-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/blur-background-com/vendors/blur-background-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blur-background-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/blur-background-com/security/blur-background-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blur-background-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://blur-background.com
- group: docs
  title: ''
  type: Documentation
  url: https://blur-background.com/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blur-background.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blur-background.com/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://blur-background.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://blur-background.com/support
coverage:
  checked: '2026-12-13'
  detail: Provider documentation is available as plain text llms.txt but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts are published.
  evidence:
  - status: 200
    url: https://blur-background.com/llms.txt
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Blur Background provides a free, on-device AI-powered background blur tool that simulates real lens aperture effects. Users can tap to focus, adjust aperture from f/1.2 to f/8, and choose round, hexagon, or cat‑eye bokeh. The service also offers face and license‑plate masking, batch processing, and optional Studio Blur and Privacy Scan credits, all without uploading photos unless using premium features. It runs entirely in the browser, ensuring privacy and no watermarks.
image: https://blur-background.com/og.jpg
layout: provider
modified: '2026-12-13'
name: Blur Background
nav: Providers
network: true
overview: 'Blur Background is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Photos, Artificial Intelligence, Background Blur, and Privacy.


  Blur Background''s developer surface includes documentation, pricing, support, and 9 more developer resources.'
plans:
- name: Blur Background Plans Pricing
  plan_count: 12
  slug: blur-background-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blur Background Domain Security
  slug: blur-background-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blur-background-com
tags:
- Photos
- Artificial Intelligence
- Background Blur
- Privacy
website: https://blur-background.com
---
