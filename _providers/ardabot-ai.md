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
  href: https://artifacts.apis.io/ardabot-ai/hosts/ardabot-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ardabot-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ardabot-ai/vendors/ardabot-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ardabot-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ardabot-ai/security/ardabot-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ardabot-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ardabot.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://gateway.ardabot.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gateway.ardabot.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ardabot.ai/translate/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@ardabot.ai
- group: other
  href: https://artifacts.apis.io/ardabot-ai/privacy/ardabot-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ardabot-ai-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: No machine‑readable API specification was found on any probed host.
  evidence:
  - status: 200
    url: https://ardabot.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ArdaBot, Inc. builds a suite of AI‑powered applications that let users translate conversations privately, access AI‑enhanced healthcare records, receive personalized tutoring, manage photography portfolios, converse with historical figures, and integrate AI inference across apps via Arda Gateway. All products focus on privacy, on‑device processing, and seamless cross‑app AI experiences.
image: https://ardabot.ai/assets/ardabot.svg
layout: provider
modified: '2026-11-02'
name: ArdaBot, Inc.
nav: Providers
network: true
overview: 'ArdaBot, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Translation, Healthcare, Education, and Photography.


  ArdaBot, Inc.''s developer surface includes documentation, support, and 7 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ardabot-ai/ardabot-ai-2026-12-08T192808.png
security:
- kind: domain-security
  name: ArdaBot, Inc. Domain Security
  slug: ardabot-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ardabot-ai
tags:
- Artificial Intelligence
- Translation
- Healthcare
- Education
- Photography
website: https://ardabot.ai/
---
