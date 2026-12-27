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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.storyco.co/terms.html
- group: other
  href: https://artifacts.apis.io/storyco/hosts/storyco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/storyco-hosts.yml
- group: other
  href: https://artifacts.apis.io/storyco/vendors/storyco-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/storyco-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.storyco.co/plans
- group: auth
  href: https://artifacts.apis.io/storyco/security/storyco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storyco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.storyco.co/
coverage:
  checked: '2026-12-22'
  detail: Provider's documentation pages exist but no machine-readable API spec was found.
  evidence:
  - status: 0
    url: https://api.storyco.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Story Co is a storytelling platform that enables creators to publish, monetize, and distribute interactive narratives across web and mobile channels. The company offers tools for collaborative writing, multimedia integration, and audience analytics, helping storytellers engage readers with rich, dynamic content. Story Co focuses on empowering independent authors and media companies to reach wider audiences while providing flexible pricing and robust support.
image: http://static1.squarespace.com/static/65c579406f8911549883f29e/t/65fc8281e772a614c8819f2d/1711047297635/Story+Co+logo.png?format=1500w
layout: provider
modified: '2026-12-22'
name: Story Co
nav: Providers
network: true
overview: 'Story Co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Storytelling, Publishing, Multimedia, Analytics, and Monetization.


  Story Co''s developer surface includes pricing and 5 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Story Co Domain Security
  slug: storyco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: storyco
tags:
- Storytelling
- Publishing
- Multimedia
- Analytics
- Monetization
website: https://www.storyco.co/
---
