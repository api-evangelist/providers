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
- description: Perq provides a marketing and lead generation platform with a developer portal at help.perq.com/en/.
  name: Perq API
  slug: perq-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/perq/llms/perq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perq-llms.txt
- group: auth
  href: https://artifacts.apis.io/perq/well-known/perq-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perq-help-security.txt
- group: agent
  href: https://artifacts.apis.io/perq/well-known/perq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perq-well-known.yml
- group: other
  href: https://artifacts.apis.io/perq/hosts/perq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perq-hosts.yml
- group: other
  href: https://artifacts.apis.io/perq/vendors/perq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perq.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.perq.com/en/
- group: company
  title: ''
  type: Blog
  url: https://perq.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.perq.com/
- group: auth
  href: https://artifacts.apis.io/perq/security/perq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perq.com
coverage:
  checked: '2026-12-19'
  detail: The developer portal at help.perq.com provides HTML documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://help.perq.com/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Perq provides a marketing and lead generation platform for multifamily property owners and managers, turning marketing spend into signed leases through integrated solutions. Their suite includes traffic and lead generation, paid media management, conversion-optimized websites, real-time PMS integration, and detailed marketing intelligence dashboards. Perq aims to streamline the leasing process, reduce acquisition costs, and deliver actionable insights across portfolios, serving owners, operators, and third‑party managers.
image: https://perq.com/wp-content/uploads/2024/03/Image-2-scaled.webp
layout: provider
modified: '2026-12-18'
name: Perq
nav: Providers
network: true
overview: 'Perq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Real Estate, Lead Generation, and Software-as-a-Service.


  Perq''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.4
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perq Domain Security
  slug: perq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perq
tags:
- Company
- Marketing
- Real Estate
- Lead Generation
- Software-as-a-Service
website: https://perq.com
---
