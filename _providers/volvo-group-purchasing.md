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
  href: https://artifacts.apis.io/volvo-group-purchasing/hosts/volvo-group-purchasing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/volvo-group-purchasing-hosts.yml
- group: other
  href: https://artifacts.apis.io/volvo-group-purchasing/vendors/volvo-group-purchasing-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/volvo-group-purchasing-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.volvogroup.com/en/suppliers/purchasing-by-volvo-group/terms-of-use.html
- group: start
  title: ''
  type: SignUp
  url: https://www.volvogroup.com/en/news-and-media/sign-up-for-volvo-group-press-releases.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.volvogroup.com/en/tools/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.volvogroup.com/en/news-and-media/news/2025/jun/volvo-construction-equipment-acquires-swecon.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VolvoGroup
- group: auth
  href: https://artifacts.apis.io/volvo-group-purchasing/security/volvo-group-purchasing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volvo-group-purchasing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.volvogroup.com/en/suppliers/purchasing-by-volvo-group.html
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.volvogroup.com/en/suppliers/purchasing-by-volvo-group.html
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Volvo Group Purchasing is the procurement division of the Volvo Group, providing purchasing services and solutions for Volvo Group companies and external partners. It focuses on strategic sourcing, supplier management, and procurement processes across the automotive and transport sectors, aiming to drive efficiency, sustainability, and innovation in the supply chain.
image: https://www.volvogroup.com/content/dam/volvo-group/markets/master/suppliers/purchasing-within-the-volvo-group/f0127290.jpg_large.jpg
layout: provider
modified: '2026-12-25'
name: Volvo Group Purchasing
nav: Providers
network: true
overview: 'Volvo Group Purchasing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Automotive, Supply Chain, and B2B.


  Volvo Group Purchasing''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.5
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Volvo Group Purchasing Domain Security
  slug: volvo-group-purchasing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: volvo-group-purchasing
tags:
- Company
- Procurement
- Automotive
- Supply Chain
- B2B
- Sustainability
website: https://www.volvogroup.com/en/suppliers/purchasing-by-volvo-group.html
---
