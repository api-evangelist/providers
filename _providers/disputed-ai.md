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
    error_semantics: documented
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Disputed.ai provides API access to its chargeback intelligence platform, offering endpoints for merchant data, dispute insights, and compliance tools as described in the Guides and Resources documenta
  name: Disputed.ai API
  slug: disputedai-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/disputed-ai/errors/disputed-ai-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/disputed-ai-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/disputed-ai/conformance/disputed-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/disputed-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/disputed-ai/llms/disputed-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/disputed-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/disputed-ai/hosts/disputed-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/disputed-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/disputed-ai/vendors/disputed-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/disputed-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://disputed.ai/news
- group: start
  title: ''
  type: Login
  url: https://app-v2.disputed.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://disputed.ai/resources/guides
- group: auth
  href: https://artifacts.apis.io/disputed-ai/security/disputed-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disputed-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://disputed.ai
- group: operate
  title: ''
  type: Support
  url: https://disputed.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://disputed.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://disputed.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://disputed.ai/privacy
coverage:
  checked: '2026-12-01'
  detail: Guides and Resources page renders content via JavaScript, preventing machine‑readable extraction of an OpenAPI spec.
  evidence:
  - status: 200
    url: https://disputed.ai/resources/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Disputed.ai provides an intelligence layer for enterprise chargebacks, offering a platform that combines data‑driven insights, automation, and expert support to help large merchants detect, prevent, and win disputes. The service integrates with major payment processors, delivers real‑time analytics, and supports MCP‑ready APIs for seamless integration into fraud‑team workflows. Founded by former SeatGeek payment leaders, Disputed.ai targets medium to large enterprises seeking to reduce chargeback losses and improve recovery rates.
layout: provider
modified: '2026-11-30'
name: Disputed.ai
nav: Providers
network: true
overview: 'Disputed.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Chargebacks, Enterprise, Artificial Intelligence, and Payments.


  Disputed.ai''s developer surface includes documentation, support, engineering blog, and 11 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 17.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Disputed.ai Domain Security
  slug: disputed-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: disputed-ai
tags:
- Fintech
- Chargebacks
- Enterprise
- Artificial Intelligence
- Payments
website: https://disputed.ai
---
