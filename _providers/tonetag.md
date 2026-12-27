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
- description: Developer portal for ToneTag offering SDKs and integration guidance.
  name: ToneTag API
  slug: tonetag-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tonetag/hosts/tonetag-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tonetag-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tonetag.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tonetag.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tonetag.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tonetag.com/developer/
- group: company
  title: ''
  type: Blog
  url: https://www.tonetag.com/blog/
- group: auth
  href: https://artifacts.apis.io/tonetag/security/tonetag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tonetag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tonetag.com
coverage:
  checked: '2026-12-23'
  detail: Developer portal provides SDK download but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.tonetag.com/developer/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: ToneTag provides AI‑powered, sound‑based proximity payment solutions that enable devices to communicate securely using audio signals. Their protocol augments traditional NFC and QR methods, allowing merchants and consumers to complete transactions simply by being near a payment terminal. The company focuses on contextual, contact‑less payments across retail, transportation, and IoT environments, leveraging multi‑directional audio exchanges to enhance user experience and security.
image: https://www.tonetag.com/wp-content/uploads/2025/08/product-icons-43.png
layout: provider
modified: '2026-12-23'
name: Tonetag
nav: Providers
network: true
overview: 'Tonetag is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Artificial Intelligence, Proximity, and Sound.


  Tonetag''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 19.5
      score: 8.3
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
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
    regime: Payments
    regime_id: payments
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tonetag Domain Security
  slug: tonetag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tonetag
tags:
- Company
- Payments
- Artificial Intelligence
- Proximity
- Sound
- IoT
website: https://www.tonetag.com
---
