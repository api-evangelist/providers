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
- description: API for Magic Insights platform, documented at the developer portal.
  name: Magic Insights API
  slug: magic-insights-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/magicinsights-ai/llms/magicinsights-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magicinsights-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/magicinsights-ai/hosts/magicinsights-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magicinsights-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/magicinsights-ai/vendors/magicinsights-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magicinsights-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/magicinsights-ai/security/magicinsights-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magicinsights-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.magicinsights.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.magicinsights.ai/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magicinsights.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magicinsights.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.magicinsights.ai/contact
coverage:
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://www.magicinsights.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Magic Insights provides an AI‑native user research platform for product and marketing teams. The service lets teams draft studies, recruit participants, and automatically generate insights using artificial intelligence. Features include AI‑drafted surveys, interview guides, prototype tests, and collaborative reporting, all accessible through a unified workspace. Magic Insights aims to turn qualitative feedback into actionable data, helping teams make evidence‑based decisions quickly.
image: https://www.magicinsights.ai/og.png
layout: provider
modified: '2026-11-17'
name: Magic Insights
nav: Providers
network: true
overview: 'Magic Insights is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, User Research, Product Management, Marketing, and Software-as-a-Service.


  Magic Insights'' developer surface includes documentation and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magicinsights-ai/magicinsights-ai-2026-12-08T225732.png
security:
- kind: domain-security
  name: Magic Insights Domain Security
  slug: magicinsights-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: magicinsights-ai
tags:
- Artificial Intelligence
- User Research
- Product Management
- Marketing
- Software-as-a-Service
website: https://www.magicinsights.ai/
---
