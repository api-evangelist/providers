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
api_count: 1
apis:
- description: Travel guide API documented at Greetwell's developer pages.
  name: Greetwell API
  slug: greetwell-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/greetwell-com/llms/greetwell-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greetwell-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/greetwell-com/well-known/greetwell-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greetwell-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/greetwell-com/hosts/greetwell-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greetwell-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/greetwell-com/vendors/greetwell-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greetwell-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greetwell.com/wf/terms
- group: operate
  title: ''
  type: Support
  url: https://www.greetwell.com/wf/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greetwell.com/wf/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greetwell.com/wf/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.greetwell.com/us/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/greetwell
- group: auth
  href: https://artifacts.apis.io/greetwell-com/security/greetwell-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greetwell-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greetwell.com/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 200
    url: https://greetwell.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: 'greetwell-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.greetwell.com/assets/images/og-default.jpg
layout: provider
modified: '2026-11-10'
name: Greetwell
nav: Providers
network: true
overview: 'Greetwell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tours, Activities, Travel, Experience, and Booking.


  Greetwell''s developer surface includes support, pricing, documentation, and 9 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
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
screenshot: https://apis.io/screenshots/greetwell-com/greetwell-com-2026-12-08T213300.png
security:
- kind: domain-security
  name: Greetwell Domain Security
  slug: greetwell-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: greetwell-com
tags:
- Tours
- Activities
- Travel
- Experience
- Booking
website: https://greetwell.com/
---
