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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/udansa-com/llms/udansa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/udansa-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/udansa-com/well-known/udansa-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/udansa-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/udansa-com/hosts/udansa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/udansa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/udansa-com/vendors/udansa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/udansa-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://udansa.com/de/register?redirect_to=%2Fde
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://udansa.com/de/datenschutz
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/udansa
- group: auth
  href: https://artifacts.apis.io/udansa-com/security/udansa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udansa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://udansa.com/
coverage:
  checked: '2026-11-27'
  detail: No public API endpoints were discovered; the provider offers a consumer app without developer access.
  evidence:
  - status: 404
    url: https://api.udansa.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-11-27'
description: 'udansa-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://res.cloudinary.com/dznqctrs6/image/upload/f_jpg,q_auto:good,w_1200,h_630,c_fill,g_auto/udansa/T%C3%A4nze/udansa/artistic-young-man-woman-professional-dancers-stylish-stage-costumes-performing-tango_fynvxd
layout: provider
modified: '2026-11-27'
name: Udansa
nav: Providers
network: true
overview: 'Udansa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dance, Event Listing, and Festival Guide.


  Udansa''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Udansa Domain Security
  slug: udansa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: udansa-com
tags:
- Dance
- Event Listing
- Festival Guide
website: https://udansa.com/
---
