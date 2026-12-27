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
    markdown_negotiation: true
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WordToClip offers a developer portal and API for programmatic access to its video clip search and generation features. Details are described on the pricing page.
  name: WordToClip API
  slug: wordtoclip-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/wordtoclip-com/plans/wordtoclip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wordtoclip-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/wordtoclip-com/security/wordtoclip-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wordtoclip-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wordtoclip-com/llms/wordtoclip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordtoclip-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/wordtoclip-com/well-known/wordtoclip-com-wordtoclip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wordtoclip-com-wordtoclip-security.txt
- group: auth
  href: https://artifacts.apis.io/wordtoclip-com/well-known/wordtoclip-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wordtoclip-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wordtoclip-com/well-known/wordtoclip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wordtoclip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wordtoclip-com/hosts/wordtoclip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wordtoclip-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wordtoclip.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.wordtoclip.com/register?next=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wordtoclip.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wordtoclip.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.wordtoclip.com/press
- group: auth
  href: https://artifacts.apis.io/wordtoclip-com/security/wordtoclip-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wordtoclip-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wordtoclip-com/security/wordtoclip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordtoclip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wordtoclip.com/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.wordtoclip.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: WordToClip provides an unofficial search platform that indexes and allows users to browse transcripts, quotes, and video clips of public figure Andrew Tate. It offers free search, clip automation, and AI‑assisted summarization, letting users find exact moments in videos and export short clips with captions and music. The service includes pricing tiers for higher usage, a developer portal, and an API for programmatic access to its content.
image: https://www.wordtoclip.com/landing/og-wordtoclip-tate-1200x630.jpg
layout: provider
modified: '2026-11-28'
name: WordToClip
nav: Providers
network: true
overview: 'WordToClip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Search, Video, Artificial Intelligence, Transcripts, and Clips.


  WordToClip''s developer surface includes signup flow, pricing, and 13 more developer resources.'
plans:
- name: WordToClip Plans Pricing
  plan_count: 4
  slug: wordtoclip-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 21.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WordToClip Domain Security
  slug: wordtoclip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: WordToClip Vulnerability Disclosure
  slug: wordtoclip-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wordtoclip-com
tags:
- Search
- Video
- Artificial Intelligence
- Transcripts
- Clips
website: https://wordtoclip.com/
---
