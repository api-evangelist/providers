---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Narrivela provides remote MCP voiceover services via a developer API documented at https://narrivela.com/docs/.
  name: Narrivela API
  slug: narrivela-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/narrivela-com/conventions/narrivela-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/narrivela-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/narrivela-com/authentication/narrivela-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/narrivela-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/narrivela-com/hosts/narrivela-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/narrivela-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/narrivela-com/vendors/narrivela-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/narrivela-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://narrivela.com/integrations/mcp/
- group: auth
  href: https://artifacts.apis.io/narrivela-com/security/narrivela-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/narrivela-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://narrivela.com/
- group: docs
  title: ''
  type: Documentation
  url: https://narrivela.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://narrivela.com/plans/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://narrivela.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://narrivela.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://narrivela.com/support/
- group: company
  title: ''
  type: About
  url: https://narrivela.com/about/
coverage:
  checked: '2026-11-19'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://narrivela.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Narrivela provides remote MCP voiceover services for AI workflows, enabling developers to generate long-form and batch audio from text scripts. Users can submit individual scripts or ordered batches to receive MP3, WAV, or ZIP files, with support for English and Mandarin Chinese voices. The platform offers a web studio for direct interaction and integrates with popular AI tools like ChatGPT, Codex, and others. Narrivela operates on a credit system, offering a free starter credit and monthly usage limits, and emphasizes open web speech services without requiring a speech-provider API key.
image: https://narrivela.com/social-card.png
layout: provider
modified: '2026-11-19'
name: Narrivela
nav: Providers
network: true
overview: 'Narrivela is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Voiceover, Artificial Intelligence, Speech, MCP, and Audio.


  Narrivela''s developer surface includes authentication, getting-started guide, documentation, pricing, support, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Narrivela Authentication
  slug: narrivela-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Narrivela Domain Security
  slug: narrivela-com-domain-security
  summary_line: TLSv1.3
slug: narrivela-com
tags:
- Voiceover
- Artificial Intelligence
- Speech
- MCP
- Audio
website: https://narrivela.com/
---
