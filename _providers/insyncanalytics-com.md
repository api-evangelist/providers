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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/insyncanalytics-com/hosts/insyncanalytics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insyncanalytics-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://insyncanalytics.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://insyncanalytics.com/insync-365/support/
- group: start
  title: ''
  type: SignUp
  url: https://istari.insyncanalytics.com/accounts/signup
- group: auth
  title: ''
  type: Security
  url: https://insyncanalytics.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://insyncanalytics.com/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://insyncanalytics.com/leadership/
- group: start
  title: ''
  type: GettingStarted
  url: https://insyncanalytics.com/insync-mcp/developer-portal/quickstart/overview/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://insyncanalytics.com/insync-mcp/developer-portal/
- group: auth
  href: https://artifacts.apis.io/insyncanalytics-com/security/insyncanalytics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insyncanalytics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insyncanalytics.com/
coverage:
  checked: '2026-11-12'
  detail: The developer portal pages render only JavaScript shells with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://insyncanalytics.com/insync-mcp/developer-portal/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: InSync Analytics provides a one‑stop fundamental data and models platform offering AI‑native MCP, WEAVE, and InSync 365 solutions. It delivers real‑time actuals, consensus, guidance, macro‑economic indicators, and management commentary via a unified API, supporting OAuth 2.1 authentication and SOC 2 Type II compliance. The platform serves analysts, developers, and enterprises seeking integrated financial data and AI‑driven insights.
layout: provider
modified: '2026-11-12'
name: InSync Analytics
nav: Providers
network: true
overview: 'InSync Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data, Artificial Intelligence, and Analytics.


  InSync Analytics'' developer surface includes support, signup flow, getting-started guide, and 8 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: InSync Analytics Domain Security
  slug: insyncanalytics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insyncanalytics-com
tags:
- Company
- Finance
- Data
- Artificial Intelligence
- Analytics
- Platform
website: https://insyncanalytics.com/
---
