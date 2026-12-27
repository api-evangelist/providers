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
  href: https://artifacts.apis.io/intryc/llms/intryc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/intryc-llms.txt
- group: other
  href: https://artifacts.apis.io/intryc/hosts/intryc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intryc-hosts.yml
- group: other
  href: https://artifacts.apis.io/intryc/vendors/intryc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intryc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.intryc.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.intryc.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.intryc.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Intryc
- group: auth
  href: https://artifacts.apis.io/intryc/security/intryc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intryc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://intryc.com
coverage:
  checked: '2026-12-17'
  detail: No public API documentation or OpenAPI spec discovered; API host api.intryc.com does not resolve.
  evidence:
  - status: NXDOMAIN
    url: https://api.intryc.com
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Intryc provides an AI‑powered quality assurance and training platform for customer support teams. It automates scoring of conversations across chat, email, tickets and calls, offers custom scorecards, calibration, dispute resolution, compliance checks, reporting signals, coaching, and simulation tools to improve agent performance and customer experience.
image: https://www.intryc.com/opengraph-image.png
layout: provider
modified: '2026-12-17'
name: Intryc
nav: Providers
network: true
overview: 'Intryc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Quality Assurance, Customer Service, and Training.


  Intryc''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Intryc Domain Security
  slug: intryc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: intryc
tags:
- Company
- Artificial Intelligence
- Quality Assurance
- Customer Service
- Training
website: https://intryc.com
---
