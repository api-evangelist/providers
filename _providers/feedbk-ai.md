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
- description: API for Feedbk platform providing interview moderation services. Documentation is at the developer portal.
  name: Feedbk API
  slug: feedbk-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/feedbk-ai/hosts/feedbk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedbk-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedbk.ai/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedbk.ai/en/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/feedbk-ai/security/feedbk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedbk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedbk.ai/
- group: company
  title: ''
  type: Blog
  url: https://feedbk.ai/de/blog/
coverage:
  checked: '2026-11-07'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec.
  evidence:
  - status: 200
    url: https://feedbk.ai/de/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Feedbk provides AI‑moderated interview platforms for market research, enabling faster qualitative insights through automated conversation, transcription, and analysis. Founded in 2024 in Germany, the service offers flexible interview tools, full‑service participant recruitment, and secure, GDPR‑compliant data handling, targeting agencies and researchers seeking rapid, AI‑driven feedback.
image: https://feedbk.ai/images/og-banner.png
layout: provider
modified: '2026-11-07'
name: Feedbk
nav: Providers
network: true
overview: 'Feedbk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Interview, Market Research, and GDPR.


  Feedbk''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Feedbk Domain Security
  slug: feedbk-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: feedbk-ai
tags:
- Company
- Artificial Intelligence
- Interview
- Market Research
- GDPR
website: https://feedbk.ai/
---
