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
- group: operate
  href: https://artifacts.apis.io/sandbox-wealth/changelog/sandbox-wealth-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sandbox-wealth-changelog.yml
- group: agent
  href: https://artifacts.apis.io/sandbox-wealth/llms/sandbox-wealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sandbox-wealth-llms.txt
- group: auth
  href: https://artifacts.apis.io/sandbox-wealth/well-known/sandbox-wealth-security-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sandbox-wealth-security-security.txt
- group: auth
  href: https://artifacts.apis.io/sandbox-wealth/well-known/sandbox-wealth-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sandbox-wealth-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sandbox-wealth/well-known/sandbox-wealth-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sandbox-wealth-well-known.yml
- group: other
  href: https://artifacts.apis.io/sandbox-wealth/hosts/sandbox-wealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sandbox-wealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/sandbox-wealth/vendors/sandbox-wealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sandbox-wealth-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.sandboxwealth.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sandboxwealth.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sandboxwealth.com/company/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.sandboxwealth.com/company/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sandboxwealth.com/en/collections/5759346-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.sandboxwealth.com/
- group: auth
  href: https://artifacts.apis.io/sandbox-wealth/security/sandbox-wealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandbox-wealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sandboxwealth.com
coverage:
  checked: '2026-12-24'
  detail: GraphQL endpoint https://api.sandboxwealth.com/graphql returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://api.sandboxwealth.com/graphql
  reason: auth-required
  state: gated
created: '2026-12-21'
description: Sandbox Wealth provides a private banking platform for enterprise wealth managers, offering banking, lending, and mortgage solutions to independent advisors and their clients. The company aggregates over 16,000 data sources and supports 16 asset classes, delivering precision, speed, and consistency in private wealth services.
layout: provider
modified: '2026-12-21'
name: Sandbox Wealth
nav: Providers
network: true
overview: 'Sandbox Wealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Private Banking, Lending, Mortgage, Wealth Management, and Advisors.


  Sandbox Wealth''s developer surface includes changelog, support, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 20.4
      score: 9.0
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 38.1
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
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sandbox Wealth Domain Security
  slug: sandbox-wealth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sandbox-wealth
tags:
- Private Banking
- Lending
- Mortgage
- Wealth Management
- Advisors
- Fintech
website: https://sandboxwealth.com
---
