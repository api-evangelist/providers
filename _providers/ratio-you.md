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
- description: API for Ratio You platform, documented at the Getting Started page.
  name: Ratio You API
  slug: ratio-you-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/ratio-you/conformance/ratio-you-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ratio-you-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ratio-you/llms/ratio-you-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ratio-you-llms.txt
- group: other
  href: https://artifacts.apis.io/ratio-you/hosts/ratio-you-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ratio-you-hosts.yml
- group: other
  href: https://artifacts.apis.io/ratio-you/vendors/ratio-you-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ratio-you-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ratiotech.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ratiotech.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ratiotech.com/glossary/pricing-models
- group: company
  title: ''
  type: Newsroom
  url: https://www.ratiotech.com/newsroom
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ratiotech.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://www.ratiotech.com/blog
- group: auth
  href: https://artifacts.apis.io/ratio-you/security/ratio-you-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ratio-you-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ratiotech.com
coverage:
  checked: '2026-12-14'
  detail: API documentation pages return HTML shells instead of machine‑readable OpenAPI specs.
  evidence:
  - status: 200
    url: https://app.ratiotech.com/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Ratio You provides a B2B closing motion platform that enables businesses to close deals faster by offering buy‑now‑pay‑later (BNPL) payment terms. The service streamlines proposals, collections, and cash flow by delivering 100% upfront payment while allowing buyers flexible repayment. It targets enterprises seeking to accelerate sales cycles and improve cash management through a modern financing solution.
image: https://cdn.prod.website-files.com/69e0068358b921f001737abe/6a88c1bebd0de6d169da08d8_og-home.png
layout: provider
modified: '2026-12-14'
name: Ratio You
nav: Providers
network: true
overview: 'Ratio You is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Buy Now Pay Later, Embedded Finance, B2B SaaS, Quote-to-Cash, and Revenue Operations.


  Ratio You''s developer surface includes pricing, getting-started guide, engineering blog, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 16.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.86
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ratio You Domain Security
  slug: ratio-you-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ratio-you
tags:
- Buy Now Pay Later
- Embedded Finance
- B2B SaaS
- Quote-to-Cash
- Revenue Operations
- Collection
website: https://ratiotech.com
---
