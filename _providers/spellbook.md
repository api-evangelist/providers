---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Spellbook is delivered primarily as a Microsoft Word add-in and a multi-document Associate agent rather than a public REST API. This entry documents the Spellbook product surface for discoverability; '
  name: Spellbook Suite
  slug: spellbook-suite
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/spellbook/plans/spellbook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spellbook-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spellbook/rate-limits/spellbook-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spellbook-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spellbook/finops/spellbook-finops.yml
  title: ''
  type: FinOps
  url: finops/spellbook-finops.yml
- group: auth
  href: https://artifacts.apis.io/spellbook/security/spellbook-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spellbook-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spellbook/security/spellbook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spellbook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spellbook.com
- group: company
  title: ''
  type: Blog
  url: https://spellbook.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://spellbook.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spellbook.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spellbook.com/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/spellbooklegal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spellbook-legal
- group: agent
  title: ''
  type: LlmsText
  url: https://spellbook.com/llms.txt
- group: other
  href: https://artifacts.apis.io/spellbook/compliance/spellbook-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spellbook-compliance.yml
created: '2026-05-23'
description: Spellbook (spellbook.com) is a generative AI platform for commercial lawyers that lives inside Microsoft Word as an add-in. Its product suite includes Review (redlining and risk identification), Draft (clause and document generation from precedents), Ask (cited answers to contract questions), Market (benchmarking contracts against market data), and Associate (multi-document workflow agents). Spellbook is used by 4,500+ in-house teams and law firms across 80+ countries and has processed over 10 million contracts. The product is sold as per-seat SaaS via direct sales and a 7-day free trial; Spellbook does not currently publish a public developer API.
finops:
- has_sources: false
  method: generated
  name: Spellbook Finops
  primary_unit: ''
  service_category: API
  slug: spellbook-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spellbook.png
layout: provider
modified: '2026-05-23'
name: Spellbook
nav: Providers
network: true
overview: 'Spellbook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Contracts, Contract Drafting, and Contract Review.


  Spellbook''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Spellbook Plans Pricing
  plan_count: 1
  slug: spellbook-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Spellbook Rate Limits
  slug: spellbook-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 15.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spellbook/spellbook-2026-06-20T194305.png
security:
- kind: domain-security
  name: Spellbook Domain Security
  slug: spellbook-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Spellbook Trust Center
  slug: spellbook-trust-center
  summary_line: SOC 2, HIPAA
slug: spellbook
tags:
- Artificial Intelligence
- Legal Tech
- Contracts
- Contract Drafting
- Contract Review
- Microsoft Word
- Redlining
- Playbooks
- In-House Legal
- Law Firms
website: https://spellbook.com
---
