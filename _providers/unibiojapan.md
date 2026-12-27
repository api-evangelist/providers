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
  href: https://artifacts.apis.io/unibiojapan/hosts/unibiojapan-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unibiojapan-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://unibio-jp.com/news/
- group: auth
  href: https://artifacts.apis.io/unibiojapan/security/unibiojapan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unibiojapan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unibio-jp.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unibio-jp.com/privacy-policy/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://unibio-jp.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: UniBio Japan株式会社 (UniBio) is a Japanese biotechnology firm focused on developing innovative bio‑based solutions for healthcare, agriculture, and environmental sustainability. The company leverages advanced genomics, synthetic biology, and AI‑driven research to create novel enzymes, microbial strains, and diagnostic tools. UniBio collaborates with academic institutions and industry partners to translate research into commercial products, aiming to improve human health and reduce ecological impact through sustainable biotechnologies.
layout: provider
modified: '2026-12-24'
name: Unibiojapan
nav: Providers
network: true
overview: Unibiojapan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Healthcare, Agriculture, Sustainability, and Japan.
random_paper: 8
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 6.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.11
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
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
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unibiojapan Domain Security
  slug: unibiojapan-domain-security
  summary_line: TLSv1.3
slug: unibiojapan
tags:
- Biotechnology
- Healthcare
- Agriculture
- Sustainability
- Japan
website: https://unibio-jp.com
---
