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
- description: Provides status data for AI services as described on the How it works page. No public machine‑readable contract was found.
  name: AI Status API
  slug: ai-status-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/aistatusdashboard-com/llms/aistatusdashboard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aistatusdashboard-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aistatusdashboard-com/hosts/aistatusdashboard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aistatusdashboard-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aistatusdashboard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aistatusdashboard.com/privacy
- group: auth
  href: https://artifacts.apis.io/aistatusdashboard-com/security/aistatusdashboard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aistatusdashboard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aistatusdashboard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aistatusdashboard.com/how-it-works
- group: start
  title: ''
  type: GettingStarted
  url: https://aistatusdashboard.com/how-it-works
- group: operate
  title: ''
  type: StatusPage
  url: https://aistatusdashboard.com/
- group: commercial
  href: https://artifacts.apis.io/aistatusdashboard-com/terms/aistatusdashboard-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aistatusdashboard-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aistatusdashboard-com/privacy/aistatusdashboard-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aistatusdashboard-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/aistatusdashboard-com/ai-preferences/aistatusdashboard-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aistatusdashboard-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: Docs page is a Next.js rendered HTML with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://aistatusdashboard.com/how-it-works
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AI Status provides a real‑time status dashboard for popular AI services such as ChatGPT, Claude, Gemini, and many others. It aggregates outage reports, reliability metrics, and alerts, presenting them in a clear, user‑friendly interface. The platform helps developers and businesses monitor AI service health, receive notifications, and understand incident histories, enabling proactive response to downtime.
image: https://aistatusdashboard.com/og/home
layout: provider
modified: '2026-11-01'
name: AI Status
nav: Providers
network: true
overview: 'AI Status is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Status, Monitoring, Dashboards, and Services.


  AI Status'' developer surface includes documentation, getting-started guide, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.09
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aistatusdashboard-com/aistatusdashboard-com-2026-12-08T092430.png
security:
- kind: domain-security
  name: AI Status Domain Security
  slug: aistatusdashboard-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aistatusdashboard-com
tags:
- Artificial Intelligence
- Status
- Monitoring
- Dashboards
- Services
website: https://aistatusdashboard.com/
---
