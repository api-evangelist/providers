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
- description: Developer portal providing real‑time train and bus departure information.
  name: Live Train Times API
  slug: live-train-times-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/livetraintimes-org/llms/livetraintimes-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livetraintimes-org-llms.txt
- group: other
  href: https://artifacts.apis.io/livetraintimes-org/hosts/livetraintimes-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livetraintimes-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/livetraintimes-org/vendors/livetraintimes-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livetraintimes-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livetraintimes.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livetraintimes.org/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.livetraintimes.org
- group: docs
  title: ''
  type: Documentation
  url: https://dev.livetraintimes.org/
- group: auth
  href: https://artifacts.apis.io/livetraintimes-org/security/livetraintimes-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livetraintimes-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livetraintimes.org/
coverage:
  checked: '2026-11-17'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://dev.livetraintimes.org
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Live Train Times provides real‑time departure information for trains and buses across 267 cities worldwide. Powered by Momego, the service offers an AI Travel Planner, extensive city coverage, and mobile apps for iOS and Android, helping travelers never miss a train again.
layout: provider
modified: '2026-11-17'
name: Live Train Times
nav: Providers
network: true
overview: 'Live Train Times is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Real-Time, and Travel.


  Live Train Times'' developer surface includes documentation and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/livetraintimes-org/livetraintimes-org-2026-12-08T225016.png
security:
- kind: domain-security
  name: Live Train Times Domain Security
  slug: livetraintimes-org-domain-security
  summary_line: TLSv1.3
slug: livetraintimes-org
tags:
- Company
- Transportation
- Real-Time
- Travel
website: https://livetraintimes.org/
---
