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
  href: https://artifacts.apis.io/libertymutualinsurancecompany/llms/libertymutualinsurancecompany-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/libertymutualinsurancecompany-llms.txt
- group: other
  href: https://artifacts.apis.io/libertymutualinsurancecompany/hosts/libertymutualinsurancecompany-hosts.yml
  title: ''
  type: Hosts
  url: hosts/libertymutualinsurancecompany-hosts.yml
- group: other
  href: https://artifacts.apis.io/libertymutualinsurancecompany/vendors/libertymutualinsurancecompany-vendors.yml
  title: ''
  type: Vendors
  url: vendors/libertymutualinsurancecompany-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.libertymutual.com/log-in
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.libertymutual.com/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.libertymutual.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/libertymutual
- group: auth
  href: https://artifacts.apis.io/libertymutualinsurancecompany/security/libertymutualinsurancecompany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/libertymutualinsurancecompany-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.libertymutual.com
coverage:
  checked: '2026-12-06'
  detail: Developer portal redirects to a login page, preventing access to API documentation.
  evidence:
  - status: 302
    url: https://developer.libertymutual.com/apis
  reason: auth-required
  state: gated
created: '2026-12-05'
description: Liberty Mutual is a leading insurance provider offering a wide range of personal and commercial insurance products, including auto, home, renters, condo, umbrella, life, and pet coverage. With over 100 years of experience, the company serves individuals and businesses across the United States, providing online quotes, policy management, claims filing, and risk protection services through its website and digital platforms.
image: https://www.libertymutual.com/static/liberty-social-icon.png
layout: provider
modified: '2026-12-05'
name: Liberty Mutual
nav: Providers
network: true
overview: 'Liberty Mutual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Auto, Homes, and Business.


  Liberty Mutual''s developer surface includes getting-started guide, documentation, and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 12.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/libertymutualinsurancecompany/libertymutualinsurancecompany-2026-12-08T224557.png
security:
- kind: domain-security
  name: Liberty Mutual Domain Security
  slug: libertymutualinsurancecompany-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: libertymutualinsurancecompany
tags:
- Company
- Insurance
- Auto
- Homes
- Business
website: https://www.libertymutual.com
---
