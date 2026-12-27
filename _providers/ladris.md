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
- description: How Ladris couples wildfire, flood and hazard models to real road networks.
  name: Ladris API
  slug: ladris-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ladris/llms/ladris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ladris-llms.txt
- group: other
  href: https://artifacts.apis.io/ladris/hosts/ladris-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ladris-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://ladris.com/leadership
- group: auth
  href: https://artifacts.apis.io/ladris/security/ladris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ladris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ladris.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ladris.com/howitworks
- group: docs
  title: ''
  type: APIReference
  url: https://ladris.com/howitworks
- group: operate
  title: ''
  type: Support
  url: https://ladris.com/contact
- group: company
  title: ''
  type: Blog
  url: https://ladris.com/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ladris.com/termsofservice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ladris.com/privacypolicy
coverage:
  checked: '2026-12-05'
  detail: Docs at https://ladris.com/howitworks are HTML pages without machine‑readable OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://ladris.com/howitworks
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Ladris is a technology company that provides API-driven solutions for data integration and workflow automation. The company focuses on enabling developers to connect disparate systems through a unified platform, offering tools for data transformation, event handling, and secure authentication. While detailed public information is limited, Ladris positions itself as a partner for enterprises seeking to streamline their digital operations via robust API services.
layout: provider
modified: '2026-12-05'
name: Ladris
nav: Providers
network: true
overview: 'Ladris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Disaster, Evacuation, Data Integration, API Platform, and Workflow Automation.


  Ladris'' developer surface includes documentation, API reference, support, engineering blog, and 7 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ladris/ladris-2026-12-08T223832.png
security:
- kind: domain-security
  name: Ladris Domain Security
  slug: ladris-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ladris
tags:
- Disaster
- Evacuation
- Data Integration
- API Platform
- Workflow Automation
website: https://ladris.com/
---
