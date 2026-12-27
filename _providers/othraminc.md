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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Othram store services.
  name: Othram Store GraphQL API
  slug: othram-store-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/othraminc/llms/othraminc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/othraminc-llms.txt
- group: agent
  href: https://artifacts.apis.io/othraminc/well-known/othraminc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/othraminc-well-known.yml
- group: other
  href: https://artifacts.apis.io/othraminc/hosts/othraminc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/othraminc-hosts.yml
- group: other
  href: https://artifacts.apis.io/othraminc/vendors/othraminc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/othraminc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://othram.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://othram.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://othram.com/press
- group: start
  title: ''
  type: Login
  url: https://othram.com/request/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/othram
- group: auth
  href: https://artifacts.apis.io/othraminc/security/othraminc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/othraminc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://othram.com
created: '2026-12-18'
description: Othraminc provides forensic DNA identification services, helping law enforcement and families solve active and cold cases through advanced genetic analysis and technology. Their platform enables rapid DNA processing, database matching, and secure data handling to deliver actionable insights for criminal investigations and missing persons cases.
image: https://othram.com/img/social/othram.png
layout: provider
modified: '2026-12-18'
name: Othraminc
nav: Providers
network: true
overview: Othraminc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Forensics, DNA, Law Enforcement, Cold Cases, and Genetic Analysis.
random_paper: 5
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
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
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Othraminc Domain Security
  slug: othraminc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: othraminc
tags:
- Forensics
- DNA
- Law Enforcement
- Cold Cases
- Genetic Analysis
website: https://othram.com
---
