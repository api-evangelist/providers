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
- group: agent
  href: https://artifacts.apis.io/bilazann-com/llms/bilazann-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bilazann-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bilazann-com/hosts/bilazann-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bilazann-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bilazann-com/vendors/bilazann-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bilazann-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bilazann.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.bilazann.com/waqi/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bilazann.com/privacy
- group: start
  title: ''
  type: Login
  url: https://waqi.bilazann.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://bilazann.com/waqi/docs
- group: auth
  href: https://artifacts.apis.io/bilazann-com/security/bilazann-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bilazann-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bilazann.com/
- group: commercial
  href: https://artifacts.apis.io/bilazann-com/terms/bilazann-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bilazann-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bilazann-com/privacy/bilazann-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bilazann-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bilazann-com/eligibility/bilazann-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bilazann-com-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract found despite accessible documentation at https://www.bilazann.com/waqi/docs.
  evidence:
  - status: 404
    url: https://www.bilazann.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Bilazann provides AI‑safe data tools for businesses, offering two products – Waqi, a read‑only AI redaction layer for business applications, and Yaqeen, a data‑infrastructure service that consolidates numbers across systems. Their mission is to let owner‑led companies run on evidence instead of guesswork, ensuring personal data is redacted before AI models see it and delivering daily briefings and audit logs. The platform emphasizes privacy, security, and transparent AI usage for decision‑making.
image: https://bilazann.com/opengraph-image?53ff28d4f563bb80
layout: provider
modified: '2026-11-02'
name: Bilazann
nav: Providers
network: true
overview: 'Bilazann is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Data, Privacy, and Business.


  Bilazann''s developer surface includes getting-started guide and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bilazann Domain Security
  slug: bilazann-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bilazann-com
tags:
- Company
- Artificial Intelligence
- Data
- Privacy
- Business
website: https://bilazann.com/
---
