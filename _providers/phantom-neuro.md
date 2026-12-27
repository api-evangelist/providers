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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/phantom-neuro/hosts/phantom-neuro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phantom-neuro-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://phantomneuro.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PhantomNeuro
- group: auth
  href: https://artifacts.apis.io/phantom-neuro/security/phantom-neuro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phantom-neuro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phantomneuro.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://phantomneuro.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://phantomneuro.com/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://phantomneuro.com/cookie-policy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://phantomneuro.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Phantom Neuro is a neurotechnology company developing minimally invasive muscle‑computer interfaces that enable precise, intuitive control of robotic devices. Their flagship platform, the Phantom X, captures muscle signals via an implanted sensor and translates them through proprietary AI into commands for assistive and augmentative robotics, aiming to bridge the gap between human intent and machine action for medical, industrial, and consumer applications. The company also runs a clinical registry to advance research and collaboration in neuro‑rehabilitation and human augmentation.
image: https://framerusercontent.com/images/AOc1cQgO3kxvp7JbrrxaouVhyHc.png
layout: provider
modified: '2026-12-18'
name: Phantom Neuro
nav: Providers
network: true
overview: Phantom Neuro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Neurotechnology, Robotics, Human Augmentation, Medical Devices, and Artificial Intelligence.
random_paper: 37
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phantom Neuro Domain Security
  slug: phantom-neuro-domain-security
  summary_line: TLSv1.3 · HSTS
slug: phantom-neuro
tags:
- Neurotechnology
- Robotics
- Human Augmentation
- Medical Devices
- Artificial Intelligence
website: https://phantomneuro.com
---
