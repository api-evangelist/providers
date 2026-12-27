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
- description: Fleetstreet provides a creator platform with AI licensing and portfolio management. Documentation is available at the user login page.
  name: Fleetstreet API
  slug: fleetstreet-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/fleetstreet-ai/llms/fleetstreet-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fleetstreet-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fleetstreet-ai/hosts/fleetstreet-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetstreet-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetstreet.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetstreet.ai/privacy
- group: auth
  href: https://artifacts.apis.io/fleetstreet-ai/security/fleetstreet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetstreet-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetstreet.ai/
- group: start
  title: ''
  type: SignUp
  url: https://fleetstreet.ai/user/signup
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://fleetstreet.ai/user/login
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: fleetstreet offers an all‑in‑one creator platform that licenses your creative work to AI on your terms. It provides a portfolio with built‑in AI licensing, A2A rails for image registration, per‑agent licences with view, derivative and train scopes, and a provable audit trail. Users can sell prints, tickets, and C2PA content credentials, with watermarked previews and a 7‑day free trial.
image: https://fleetstreet.ai/img/og-default.jpg
layout: provider
modified: '2026-11-08'
name: fleetstreet
nav: Providers
network: true
overview: 'fleetstreet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Licensing, Portfolio, and Creators.


  fleetstreet''s developer surface includes signup flow and 6 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetstreet-ai/fleetstreet-ai-2026-12-08T205848.png
security:
- kind: domain-security
  name: fleetstreet Domain Security
  slug: fleetstreet-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fleetstreet-ai
tags:
- Company
- Artificial Intelligence
- Licensing
- Portfolio
- Creators
website: https://fleetstreet.ai/
---
