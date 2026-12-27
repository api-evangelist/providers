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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://actuallyasked.com/guides
- group: commercial
  href: https://artifacts.apis.io/actuallyasked-com/plans/actuallyasked-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actuallyasked-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/actuallyasked-com/llms/actuallyasked-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actuallyasked-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/actuallyasked-com/well-known/actuallyasked-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/actuallyasked-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/actuallyasked-com/hosts/actuallyasked-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/actuallyasked-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/actuallyasked-com/security/actuallyasked-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actuallyasked-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://actuallyasked.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://actuallyasked.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://actuallyasked.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://actuallyasked.com/privacy
- group: commercial
  href: https://artifacts.apis.io/actuallyasked-com/terms/actuallyasked-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/actuallyasked-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/actuallyasked-com/privacy/actuallyasked-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/actuallyasked-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/actuallyasked-com/eligibility/actuallyasked-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/actuallyasked-com-eligibility.yml
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on discovered hosts.
  evidence:
  - status: 0
    url: https://api.actuallyasked.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Actually Asked provides an AI-powered FAQ solution for websites and Shopify stores, enabling inline FAQs, highlighted text queries, self‑improving knowledge bases, weekly gap reports, lead capture, and a suite of free tools such as FAQ gap finder and llms.txt generator. The platform integrates with major site builders like Shopify, WordPress, Webflow, Framer, Squarespace, and supports AI assistants including Claude, ChatGPT, Cursor, and Codex. It offers a free tier with up to 50 AI answers per month and paid plans for higher usage.
image: https://actuallyasked.com/assets/share/home-8f358d0d.png
layout: provider
modified: '2026-10-31'
name: Actually Asked
nav: Providers
network: true
overview: 'Actually Asked is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Faq, Shopify, Integration, and Software-as-a-Service.


  Actually Asked''s developer surface includes documentation, pricing, and 11 more developer resources.'
plans:
- name: Actually Asked Plans Pricing
  plan_count: 4
  slug: actuallyasked-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Actually Asked Rate Limits
  slug: actuallyasked-com-rate-limits
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/actuallyasked-com/actuallyasked-com-2026-12-08T090937.png
security:
- kind: domain-security
  name: Actually Asked Domain Security
  slug: actuallyasked-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: actuallyasked-com
tags:
- Artificial Intelligence
- Faq
- Shopify
- Integration
- Software-as-a-Service
- Company
website: https://actuallyasked.com/
---
