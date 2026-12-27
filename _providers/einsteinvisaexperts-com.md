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
  href: https://artifacts.apis.io/einsteinvisaexperts-com/llms/einsteinvisaexperts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/einsteinvisaexperts-com-llms.txt
- group: other
  href: https://artifacts.apis.io/einsteinvisaexperts-com/hosts/einsteinvisaexperts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/einsteinvisaexperts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/einsteinvisaexperts-com/vendors/einsteinvisaexperts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/einsteinvisaexperts-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.einsteinvisaexperts.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.einsteinvisaexperts.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.einsteinvisaexperts.com/blog
- group: auth
  href: https://artifacts.apis.io/einsteinvisaexperts-com/security/einsteinvisaexperts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/einsteinvisaexperts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.einsteinvisaexperts.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.einsteinvisaexperts.com
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: Einstein Visa Experts helps founders, researchers, engineers, artists and athletes build and present the evidence for O-1, EB-1 and EB-2 NIW visa petitions. The company provides consultation, document preparation, and filing services through a licensed immigration attorney, aiming to streamline the extraordinary‑ability visa process for innovators worldwide.
image: https://cdn.prod.website-files.com/6ad5737dfa1fc436faa164c9/6ad5bd685dbe4dcf6461d94c_ev-og-image.png
layout: provider
modified: '2026-11-22'
name: Einstein Visa Experts
nav: Providers
network: true
overview: 'Einstein Visa Experts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Immigration, Visa, Consulting, and O-1.


  Einstein Visa Experts'' developer surface includes engineering blog and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 8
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
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Einstein Visa Experts Domain Security
  slug: einsteinvisaexperts-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: einsteinvisaexperts-com
tags:
- Company
- Immigration
- Visa
- Consulting
- O-1
- EB-1
- EB-2 NIW
website: https://www.einsteinvisaexperts.com
---
