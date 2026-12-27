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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/aiaud-io/plans/aiaud-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiaud-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aiaud-io/llms/aiaud-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiaud-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiaud-io/well-known/aiaud-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiaud-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiaud-io/hosts/aiaud-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiaud-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiaud-io/vendors/aiaud-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiaud-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiaud.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aiaud.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiaud.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aiaud.io/pricing
- group: auth
  href: https://artifacts.apis.io/aiaud-io/security/aiaud-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiaud-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiaud.io
- group: docs
  title: ''
  type: Documentation
  url: https://aiaud.io/llms.txt
coverage:
  checked: '2026-12-23'
  detail: Provider documentation is a SPA with no publicly accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://aiaud.io/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: AIAud.io provides a free AI-powered audio generator that creates layered ambient soundscapes based on textual descriptions of places or moods. Users can customize, mix, and export seamless loops or hour‑long renders directly in the browser, with free credits available after email verification. The service focuses on generating immersive audio environments for creative projects, games, and relaxation.
image: https://aiaud.io/og.jpg
layout: provider
modified: '2026-12-23'
name: aiaud.io
nav: Providers
network: true
overview: 'aiaud.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Audio, Generator, and Ambient.


  aiaud.io''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
plans:
- name: aiaud.io Plans Pricing
  plan_count: 9
  slug: aiaud-io-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: aiaud.io Domain Security
  slug: aiaud-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aiaud-io
tags:
- Company
- Artificial Intelligence
- Audio
- Generator
- Ambient
- Creative
website: https://aiaud.io
---
