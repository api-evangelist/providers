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
  href: https://artifacts.apis.io/glamsquad/llms/glamsquad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glamsquad-llms.txt
- group: auth
  href: https://artifacts.apis.io/glamsquad/well-known/glamsquad-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glamsquad-help-security.txt
- group: agent
  href: https://artifacts.apis.io/glamsquad/well-known/glamsquad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glamsquad-well-known.yml
- group: other
  href: https://artifacts.apis.io/glamsquad/hosts/glamsquad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glamsquad-hosts.yml
- group: other
  href: https://artifacts.apis.io/glamsquad/vendors/glamsquad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glamsquad-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glamsquad.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.glamsquad.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glamsquad.com/privacypolicy
- group: company
  title: ''
  type: Newsroom
  url: https://glamsquad.com/press
- group: start
  title: ''
  type: Login
  url: https://glamsquad.com/signin
- group: company
  title: ''
  type: Blog
  url: https://glamsquad.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.glamsquad.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Glamsquad
- group: auth
  href: https://artifacts.apis.io/glamsquad/security/glamsquad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glamsquad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glamsquad.com
coverage:
  checked: '2026-12-02'
  detail: API host api.glamsquad.com returns no OpenAPI or other machine‑readable contract at common spec endpoints
  evidence:
  - status: failed
    url: https://api.glamsquad.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Glamsquad provides on-demand, in‑home hair, makeup, and nail services across the United States. Founded by a team of beauty professionals and engineers, the platform connects licensed stylists with customers for events, weddings, and everyday appointments. With over 200,000 satisfied customers and a network of 2,000+ beauty professionals, Glamsquad offers a range of services through its website and mobile app, emphasizing convenience, quality, and personalized beauty experiences.
image: https://glamsquad.com/images/new-gs-wordmark-logo.svg
layout: provider
modified: '2026-12-02'
name: Glamsquad
nav: Providers
network: true
overview: 'Glamsquad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hair Services, Makeup Services, Nail Services, Event Beauty, and In‑Home Services.


  Glamsquad''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glamsquad/glamsquad-2026-12-08T212436.png
security:
- kind: domain-security
  name: Glamsquad Domain Security
  slug: glamsquad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glamsquad
tags:
- Hair Services
- Makeup Services
- Nail Services
- Event Beauty
- In‑Home Services
website: https://glamsquad.com
---
