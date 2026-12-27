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
  href: https://artifacts.apis.io/bromputers-co-uk/llms/bromputers-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bromputers-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/bromputers-co-uk/hosts/bromputers-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bromputers-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/bromputers-co-uk/vendors/bromputers-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bromputers-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bromputers-co-uk/security/bromputers-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bromputers-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bromputers.co.uk/
- group: start
  title: ''
  type: GettingStarted
  url: https://bromputers.co.uk/#services
- group: company
  title: ''
  type: Blog
  url: https://bromputers.co.uk/blog/
- group: operate
  title: ''
  type: Contact
  url: https://bromputers.co.uk/#contact
coverage:
  checked: '2026-11-03'
  detail: The provider's website offers no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://bromputers.co.uk/
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: Family‑run web and software studio building websites, custom software and automation for small businesses across the UK. They offer ongoing care plans, fixed‑quote projects and a free website health check tool.
image: https://bromputers.co.uk/images/og-image.jpg
layout: provider
modified: '2026-11-03'
name: Bromputers
nav: Providers
network: true
overview: 'Bromputers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Websites, Custom Software, Automation, Small Business, and Hosting.


  Bromputers'' developer surface includes getting-started guide, engineering blog, and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.1
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bromputers Domain Security
  slug: bromputers-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bromputers-co-uk
tags:
- Websites
- Custom Software
- Automation
- Small Business
- Hosting
- Care Plans
website: https://bromputers.co.uk/
---
