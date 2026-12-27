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
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Bite Ninja's virtual cashier platform, covering ninjas endpoints.
  name: Bite Ninja API
  slug: bite-ninja-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bite-ninja/llms/bite-ninja-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bite-ninja-llms.txt
- group: agent
  href: https://artifacts.apis.io/bite-ninja/well-known/bite-ninja-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bite-ninja-well-known.yml
- group: other
  href: https://artifacts.apis.io/bite-ninja/hosts/bite-ninja-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bite-ninja-hosts.yml
- group: other
  href: https://artifacts.apis.io/bite-ninja/vendors/bite-ninja-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bite-ninja-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.biteninja.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.biteninja.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bite-ninja
- group: company
  title: ''
  type: Blog
  url: https://www.biteninja.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.biteninja.com/reference/ninjas
- group: docs
  title: ''
  type: Documentation
  url: https://docs.biteninja.com/
- group: auth
  href: https://artifacts.apis.io/bite-ninja/security/bite-ninja-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bite-ninja-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biteninja.com
created: '2026-12-10'
description: Bite Ninja provides remote labor technology for quick‑service restaurants, enabling virtual cashiers to take orders via a cloud‑based platform. Their solution streamlines operations, reduces labor costs, and offers flexible staffing across multiple locations. Founded as a Y‑Combinator backed startup, Bite Ninja was later acquired by Voicify, expanding its AI‑driven capabilities for the restaurant industry.
layout: provider
modified: '2026-12-10'
name: Bite Ninja
nav: Providers
network: true
overview: 'Bite Ninja is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Remote Work, Restaurant Tech, Staffing, and Artificial Intelligence.


  Bite Ninja''s developer surface includes engineering blog, API reference, documentation, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 4.8
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bite Ninja Domain Security
  slug: bite-ninja-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bite-ninja
tags:
- Company
- Remote Work
- Restaurant Tech
- Staffing
- Artificial Intelligence
website: https://www.biteninja.com
---
