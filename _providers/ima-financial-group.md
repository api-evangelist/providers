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
  href: https://artifacts.apis.io/ima-financial-group/llms/ima-financial-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ima-financial-group-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imacorp.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imacorp.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://imacorp.com/leadership
- group: other
  href: https://artifacts.apis.io/ima-financial-group/hosts/ima-financial-group-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ima-financial-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/ima-financial-group/vendors/ima-financial-group-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ima-financial-group-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ima-financial-group/security/ima-financial-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ima-financial-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imacorp.com
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI/GraphQL/AsyncAPI spec was found on the provider's documentation site.
  evidence:
  - status: 200
    url: https://imacorp.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: IMA Financial Group provides financial services and technology solutions for institutional investors, private market participants, and corporate finance teams. The company offers platforms for liquidity solutions, private market data, and investment management tools, aiming to streamline capital formation and secondary market transactions. Through its suite of products, IMA Financial Group enables efficient share trading, valuation analytics, and compliance reporting for private securities.
image: https://imacorp.com/wp-content/uploads/2024/08/Website_Hero_LG-scaled.jpg
layout: provider
modified: '2026-12-03'
name: IMA Financial Group
nav: Providers
network: true
overview: IMA Financial Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Financial Services, Technology, and Institutional Investors.
random_paper: 11
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ima-financial-group/ima-financial-group-2026-12-08T220036.png
security:
- kind: domain-security
  name: IMA Financial Group Domain Security
  slug: ima-financial-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ima-financial-group
tags:
- Company
- Insurance
- Financial Services
- Technology
- Institutional Investors
- Private Markets
website: https://imacorp.com
---
