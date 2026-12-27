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
  href: https://artifacts.apis.io/reveri/plans/reveri-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reveri-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/reveri/llms/reveri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reveri-llms.txt
- group: other
  href: https://artifacts.apis.io/reveri/hosts/reveri-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reveri-hosts.yml
- group: other
  href: https://artifacts.apis.io/reveri/vendors/reveri-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reveri-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reveri.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reveri.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reveri.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.reveri.com/media
- group: auth
  href: https://artifacts.apis.io/reveri/security/reveri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reveri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reveri.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.reveri.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Reveri is a self‑hypnosis app founded by Stanford psychiatrist Dr. David Spiegel and entrepreneur Ariel Poler. The platform offers guided hypnosis sessions to help users manage stress, anxiety, sleep, chronic pain, habit change, focus, and nutrition, all without drugs. It combines decades of research with a mobile‑first experience, providing a free 7‑day trial and subscription plans. Users can explore scientific research, success stories, and a knowledge base, while the service emphasizes evidence‑based practice and privacy.
image: https://www.reveri.com/assets/david-og.jpg
layout: provider
modified: '2026-12-20'
name: Reveri
nav: Providers
network: true
overview: 'Reveri is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Self-hypnosis, Mental Health, Wellness, Mobile App, and Research.


  Reveri''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Reveri Plans Pricing
  plan_count: 3
  slug: reveri-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Reveri Domain Security
  slug: reveri-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reveri
tags:
- Self-hypnosis
- Mental Health
- Wellness
- Mobile App
- Research
website: https://www.reveri.com/
---
