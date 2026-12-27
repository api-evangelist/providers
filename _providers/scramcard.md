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
  href: https://artifacts.apis.io/scramcard/hosts/scramcard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scramcard-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scramcard.com/privacy
- group: auth
  href: https://artifacts.apis.io/scramcard/security/scramcard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scramcard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scramcard.com
coverage:
  checked: '2026-12-21'
  detail: No public developer documentation or API specification was found on scramcard.com or api.scramcard.com.
  evidence:
  - status: 404
    url: https://scramcard.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: ScramCard is a fintech security company offering token‑based purchase protection and identity authentication solutions. Founded in 2014, it provides Duo and One products that help banks, brands, enterprises and consumers prevent fraud and secure transactions. The company aims to create a world without financial fraud and identity theft, delivering convenient, highly secure payment and identity protection services worldwide.
image: https://scramcard.com/wp-content/uploads/2024/05/Floating-One-Duo-2-1024x713.png
layout: provider
modified: '2026-12-21'
name: Scramcard
nav: Providers
network: true
overview: Scramcard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Security, Payments, Identity, and Fraud Prevention.
random_paper: 24
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.26
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scramcard Domain Security
  slug: scramcard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scramcard
tags:
- Fintech
- Security
- Payments
- Identity
- Fraud Prevention
- Company
website: https://scramcard.com
---
