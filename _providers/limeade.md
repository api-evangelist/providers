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
  href: https://artifacts.apis.io/limeade/llms/limeade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limeade-llms.txt
- group: other
  href: https://artifacts.apis.io/limeade/hosts/limeade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limeade-hosts.yml
- group: other
  href: https://artifacts.apis.io/limeade/vendors/limeade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limeade-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.webmdhealthservices.com/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.webmdhealthservices.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.webmdhealthservices.com/news
- group: start
  title: ''
  type: Login
  url: https://www.webmdhealthservices.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.webmdhealthservices.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.webmdhealthservices.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/limeade
- group: auth
  href: https://artifacts.apis.io/limeade/security/limeade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limeade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.limeade.com/
coverage:
  checked: '2026-12-06'
  detail: Documentation redirects to a WebMD page with no public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.limeade.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Limeade provides a well‑being platform that helps employers improve employee engagement, retention, and overall health. By integrating with tools like Microsoft Teams and offering clinical analytics, Limeade enables organizations to infuse well‑being into work, personalize employee experiences, and measure ROI through data‑driven insights. The platform supports solutions for well‑being, employee engagement, and platform integrations, serving enterprises, resellers, and consultants worldwide.
image: https://www.webmdhealthservices.com/wp-content/uploads/2025/01/whs-home-engagement.jpg
layout: provider
modified: '2026-12-05'
name: Limeade
nav: Providers
network: true
overview: 'Limeade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Wellbeing, Human Resources, Engagement, Health Analytics, and Enterprise.


  Limeade''s developer surface includes support, engineering blog, and 10 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 11.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limeade/limeade-2026-12-08T224730.png
security:
- kind: domain-security
  name: Limeade Domain Security
  slug: limeade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: limeade
tags:
- Employee Wellbeing
- Human Resources
- Engagement
- Health Analytics
- Enterprise
website: https://www.limeade.com/
---
