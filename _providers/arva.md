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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arva AI platform API for banking decision automation
  name: Arva API
  slug: arva-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/arva/well-known/arva-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arva-well-known.yml
- group: other
  href: https://artifacts.apis.io/arva/hosts/arva-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arva-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://arva.ai/trust
- group: company
  title: ''
  type: Newsroom
  url: https://arva.ai/press
- group: start
  title: ''
  type: Login
  url: https://arva.ai/login
- group: auth
  href: https://artifacts.apis.io/arva/security/arva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arva.ai/
- group: company
  title: ''
  type: Blog
  url: https://arva.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://arva.ai/platform/agentstudio
- group: docs
  title: ''
  type: APIReference
  url: https://arva.ai/platform/agentcore
- group: start
  title: ''
  type: GettingStarted
  url: https://arva.ai/book-a-demo
- group: operate
  title: ''
  type: Support
  url: https://arva.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arva.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arva.ai/legal/privacy-policy
- group: other
  href: https://artifacts.apis.io/arva/privacy/arva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arva/compliance/arva-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arva-compliance.yml
coverage:
  checked: '2026-10-29'
  detail: API documentation redirects to a login page requiring partner credentials
  evidence:
  - status: 200
    url: https://docs.arva.ai/login?redirect=%2F
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Arva AI provides advanced artificial intelligence solutions for banking decisions, offering research-driven models that automate high‑risk financial processes such as fraud detection, compliance, and lending. Their platform delivers accurate, scalable AI agents that integrate into banking operations, trusted by regulated institutions worldwide. Arva’s technology aims to move critical decisions beyond human‑in‑the‑loop, enhancing efficiency and security across the financial sector.
image: https://framerusercontent.com/images/Vw8hmk7y9elurzUNj3IRstU8.jpg
layout: provider
modified: '2026-10-29'
name: Arva
nav: Providers
network: true
overview: 'Arva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Banking, Fintech, and Machine Learning.


  Arva''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, and 11 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 21.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arva/arva-2026-11-03T121141.png
security:
- kind: domain-security
  name: Arva Domain Security
  slug: arva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arva
tags:
- Company
- Artificial Intelligence
- Banking
- Fintech
- Machine Learning
website: https://www.arva.ai/
---
