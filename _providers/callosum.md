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
  href: https://artifacts.apis.io/callosum/hosts/callosum-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callosum-hosts.yml
- group: other
  href: https://artifacts.apis.io/callosum/vendors/callosum-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callosum-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.callosum.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.callosum.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.callosum.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.callosum.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.callosum.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.callosum.com/
- group: company
  title: ''
  type: Blog
  url: https://www.callosum.com/blog
- group: auth
  href: https://artifacts.apis.io/callosum/security/callosum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callosum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.callosum.com/
coverage:
  checked: '2026-12-13'
  detail: The main website is a JavaScript‑rendered single‑page app with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.callosum.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Callosum is a technology company focused on co‑evolving chips and artificial intelligence. Their platform integrates advanced semiconductor design with AI‑driven optimization, aiming to accelerate hardware innovation for edge and cloud applications. The company emphasizes open collaboration, offering research insights, developer resources, and partnerships to push the boundaries of intelligent hardware.
layout: provider
modified: '2026-12-13'
name: Callosum
nav: Providers
network: true
overview: 'Callosum is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Callosum''s developer surface includes getting-started guide, documentation, engineering blog, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Callosum Domain Security
  slug: callosum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: callosum
tags:
- Company
website: https://www.callosum.com/
---
