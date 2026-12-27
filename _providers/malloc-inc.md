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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/malloc-inc/plans/malloc-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/malloc-inc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/malloc-inc/llms/malloc-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/malloc-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/malloc-inc/hosts/malloc-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/malloc-inc-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mallocprivacy.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mallocprivacy.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.mallocprivacy.com/?gi=921ac1af495d
- group: auth
  href: https://artifacts.apis.io/malloc-inc/security/malloc-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/malloc-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mallocprivacy.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mallocprivacy.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Malloc Inc provides AI-powered privacy and data security solutions, including a VPN and anti‑spyware protection for mobile devices. Their platform guards users against hackers, trackers, and cyber threats while maintaining privacy, leveraging advanced AI to detect and block threats in real time. Trusted by millions worldwide, Malloc aims to keep personal data safe in 2025 and beyond.
image: https://www.mallocprivacy.com/assets/img/og_image.png
layout: provider
modified: '2026-12-21'
name: Malloc Inc
nav: Providers
network: true
overview: 'Malloc Inc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include VPN, Mobile Security, Spyware Detection, Privacy Protection, and Data Security.


  Malloc Inc''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
plans:
- name: Malloc Inc Plans Pricing
  plan_count: 0
  slug: malloc-inc-plans-pricing
random_paper: 31
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Malloc Inc Domain Security
  slug: malloc-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: malloc-inc
tags:
- VPN
- Mobile Security
- Spyware Detection
- Privacy Protection
- Data Security
- Android
website: https://mallocprivacy.com/
---
