---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Integration with Anthropic Claude via OAuth, allowing AI queries on Rankshawk data.
  name: Claude Integration
  slug: claude-integration
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://www.rankshawk.com/docs/claude
- group: commercial
  href: https://artifacts.apis.io/rankshawk-com/plans/rankshawk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rankshawk-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rankshawk-com/conformance/rankshawk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rankshawk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rankshawk-com/well-known/rankshawk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rankshawk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rankshawk-com/hosts/rankshawk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rankshawk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rankshawk-com/vendors/rankshawk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rankshawk-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.rankshawk.com/sign-in
- group: auth
  href: https://artifacts.apis.io/rankshawk-com/security/rankshawk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rankshawk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rankshawk.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rankshawk.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.rankshawk.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rankshawk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rankshawk.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.rankshawk.com/support
coverage:
  checked: '2026-11-23'
  detail: Documentation page exists but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec.
  evidence:
  - status: 200
    url: https://www.rankshawk.com/docs/claude
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Ranks Hawk is a competitor SEO intelligence platform that monitors rivals' search rankings, new content, backlinks, and AI citations. It provides weekly action lists, keyword opportunity insights, and AI mention tracking for SaaS marketing and growth teams. Founded in 2026 and operated by Clim Stefan in Romania, the service offers tiered pricing per tracked domain with month-to-month contracts.
image: https://www.rankshawk.com/opengraph-image?71e4a7f249bc0fae
layout: provider
modified: '2026-11-22'
name: Ranks Hawk
nav: Providers
network: true
overview: 'Ranks Hawk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Competitor Intelligence, Software-as-a-Service, and Marketing.


  Ranks Hawk''s developer surface includes documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Ranks Hawk Plans Pricing
  plan_count: 2
  slug: rankshawk-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ranks Hawk Domain Security
  slug: rankshawk-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rankshawk-com
tags:
- Company
- SEO
- Competitor Intelligence
- Software-as-a-Service
- Marketing
website: https://www.rankshawk.com/
---
