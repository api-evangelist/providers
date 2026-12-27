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
  href: https://artifacts.apis.io/toongen-app/llms/toongen-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toongen-app-llms.txt
- group: other
  href: https://artifacts.apis.io/toongen-app/hosts/toongen-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toongen-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/toongen-app/vendors/toongen-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toongen-app-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://toongen.app/playground
- group: auth
  href: https://artifacts.apis.io/toongen-app/security/toongen-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toongen-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toongen.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toongen.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toongen.app/terms-of-service
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://api.toongen.app/mcp
  - status: 200
    url: https://toongen.app/
  reason: no-developer-program
  state: none
created: '2026-11-26'
description: ToonGen provides personalized storybooks and animated videos starring children, generated from uploaded photos using AI. Users can create custom books, videos, and anime‑style filters, order printed copies delivered in India, and preview the first pages for free. The service emphasizes privacy, offering detailed policies on data handling and deletion, and operates under the guidance of founder Somasundaram M.
image: https://toongen.app/og-image-v2.png
layout: provider
modified: '2026-11-26'
name: ToonGen
nav: Providers
network: true
overview: 'ToonGen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Storybooks and Digital Media.


  ToonGen''s developer surface includes sandbox and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ToonGen Domain Security
  slug: toongen-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toongen-app
tags:
- Storybooks
- Digital Media
website: https://toongen.app/
---
