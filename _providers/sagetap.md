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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is provided via the Help Center but no machine‑readable contract (OpenAPI/GraphQL/etc.) was found.
  name: Sagetap API
  slug: sagetap-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sagetap/llms/sagetap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sagetap-llms.txt
- group: auth
  href: https://artifacts.apis.io/sagetap/well-known/sagetap-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sagetap-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sagetap/well-known/sagetap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sagetap-well-known.yml
- group: other
  href: https://artifacts.apis.io/sagetap/hosts/sagetap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sagetap-hosts.yml
- group: other
  href: https://artifacts.apis.io/sagetap/vendors/sagetap-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sagetap-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.sagetap.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sagetap.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.sagetap.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://help.sagetap.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sagetap
- group: auth
  href: https://artifacts.apis.io/sagetap/security/sagetap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sagetap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sagetap.io
coverage:
  checked: '2026-12-19'
  detail: Help Center provides documentation but no OpenAPI/GraphQL/AsyncAPI contract was found.
  evidence:
  - status: 200
    url: https://help.sagetap.io/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Sagetap provides a platform that enables anonymous evaluation of AI and security vendors. Users can submit queries and receive unbiased assessments without revealing their identity, helping organizations make informed decisions while preserving privacy. The service aggregates vendor data, performance metrics, and expert analyses, offering a comprehensive view of the market. Sagetap aims to streamline vendor selection, reduce bias, and enhance security posture through transparent, data‑driven insights.
image: https://cdn.prod.website-files.com/67444cf7f55c267d92a492e6/6b1734c4d8fd26908996b894_page-default-share.jpg
layout: provider
modified: '2026-12-18'
name: Sagetap
nav: Providers
network: true
overview: 'Sagetap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Vendor Evaluation, and Privacy.


  Sagetap''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sagetap Domain Security
  slug: sagetap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sagetap
tags:
- Company
- Artificial Intelligence
- Security
- Vendor Evaluation
- Privacy
website: https://www.sagetap.io
---
