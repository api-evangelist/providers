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
- description: Public API referenced in Coupl documentation (no machine-readable spec found).
  name: Coupl API
  slug: coupl-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/coupl/llms/coupl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupl-llms.txt
- group: other
  href: https://artifacts.apis.io/coupl/hosts/coupl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupl-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupl.money/terms-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupl.money/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://coupl.money/blog
- group: auth
  href: https://artifacts.apis.io/coupl/security/coupl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupl.money/
coverage:
  checked: '2026-12-15'
  detail: Coupl provides a public website but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://api.coupl.money/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Coupl (coupl.money) is India's first zero‑balance joint account for couples — a shared wallet with matching RuPay cards, real‑time expense tracking, rewards on every spend, and a mobile app that opens in seconds. Backed by Y Combinator, the service aims to simplify couples' finances and promote transparent money management.
image: https://coupl.money/images/coupl-bg.png
layout: provider
modified: '2026-12-14'
name: Coupl
nav: Providers
network: true
overview: 'Coupl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Banking, Mobile App, and Couples.


  Coupl''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.99
      facet: regulatory
      mean: 20.4
      score: 7.1
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Coupl Domain Security
  slug: coupl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coupl
tags:
- Fintech
- Payments
- Banking
- Mobile App
- Couples
- Y Combinator
website: https://coupl.money/
---
