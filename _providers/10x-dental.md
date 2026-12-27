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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/10x-dental/hosts/10x-dental-hosts.yml
  title: ''
  type: Hosts
  url: hosts/10x-dental-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.10xdental.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.10xdental.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.10xdental.com/blog
- group: auth
  href: https://artifacts.apis.io/10x-dental/security/10x-dental-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/10x-dental-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.10xdental.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.10xdental.com/
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: 10x Dental provides an AI‑powered patient recall and treatment follow‑up platform for dental practices. It automates outreach via voice, text and email to fill unscheduled treatment slots, integrates with major practice management systems, and helps clinics increase revenue while reducing front‑desk workload. Backed by Y Combinator, the service emphasizes security with encrypted data and HIPAA‑compatible agreements.
image: https://www.10xdental.com/opengraph-image?c3c4b634eff27c7c
layout: provider
modified: '2026-12-06'
name: 10x Dental
nav: Providers
network: true
overview: '10x Dental is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Patient Recall, Treatment Follow‑up, and Healthcare AI.


  10x Dental''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/10x-dental/10x-dental-2026-12-08T090404.png
security:
- kind: domain-security
  name: 10x Dental Domain Security
  slug: 10x-dental-domain-security
  summary_line: TLSv1.2 · DMARC
slug: 10x-dental
tags:
- Artificial Intelligence
- Patient Recall
- Treatment Follow‑up
- Healthcare AI
website: https://www.10xdental.com/
---
