---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: MarkIt provides AI‑powered bookmark and content organization APIs as described on the About page.
  name: MarkIt API
  slug: markit-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mark-it-co/plans/mark-it-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mark-it-co-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://mark-it.co/security-policy
- group: agent
  href: https://artifacts.apis.io/mark-it-co/llms/mark-it-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mark-it-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/mark-it-co/well-known/mark-it-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mark-it-co-security.txt
- group: agent
  href: https://artifacts.apis.io/mark-it-co/well-known/mark-it-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mark-it-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/mark-it-co/hosts/mark-it-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mark-it-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/mark-it-co/vendors/mark-it-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mark-it-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mark-it-co/security/mark-it-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mark-it-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mark-it-co/security/mark-it-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mark-it-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mark-it.co/
- group: docs
  title: ''
  type: Documentation
  url: https://mark-it.co/about
- group: commercial
  title: ''
  type: Pricing
  url: https://mark-it.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mark-it.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mark-it.co/terms
coverage:
  checked: '2026-11-17'
  detail: OpenAPI endpoint requires authentication, returning 401 without token.
  evidence:
  - status: 401
    url: https://mark-it.co/api/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-17'
description: MarkIt is an AI-powered bookmark and content organizer that consolidates links, screenshots, notes, and files from various apps into a single searchable workspace. Founded by Tomer Ezri in Tel Aviv, it offers semantic search, automatic tagging, and AI summaries, with a free tier providing 10 AI summaries per month. The service emphasizes privacy, encrypting user data and never selling it.
image: https://mark-it.co/opengraph-image?4ea5f9c816d55a64
layout: provider
modified: '2026-11-17'
name: MarkIt
nav: Providers
network: true
overview: 'MarkIt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Bookmarking, Content Organization, Semantic Search, and Privacy.


  MarkIt''s developer surface includes documentation, pricing, and 12 more developer resources.'
plans:
- name: MarkIt Plans Pricing
  plan_count: 1
  slug: mark-it-co-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 19.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MarkIt Domain Security
  slug: mark-it-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MarkIt Vulnerability Disclosure
  slug: mark-it-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mark-it-co
tags:
- Artificial Intelligence
- Bookmarking
- Content Organization
- Semantic Search
- Privacy
website: https://mark-it.co/
---
