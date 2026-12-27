---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/vontive/llms/vontive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vontive-llms.txt
- group: other
  href: https://artifacts.apis.io/vontive/hosts/vontive-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vontive-hosts.yml
- group: other
  href: https://artifacts.apis.io/vontive/vendors/vontive-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vontive-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.vontive.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vontive
- group: auth
  href: https://artifacts.apis.io/vontive/security/vontive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vontive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vontive/security/vontive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vontive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vontive.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vontive.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.vontive.com/resources
- group: start
  title: ''
  type: Login
  url: https://servicing.vontive.com/
- group: auth
  title: ''
  type: Security
  url: https://www.vontive.com/security
- group: company
  title: ''
  type: Careers
  url: https://www.vontive.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vontive.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vontive.com/privacy
created: '2026-12-24'
description: Vontive, Inc. is a US real estate credit company that builds infrastructure for business-purpose lending. It brings software and capital together to produce business-purpose mortgages for homebuilders, real estate investors and rental-property owners. Its offering includes white-label lending products, so banks, credit unions, mortgage lenders, private lenders and real estate brands can sell mortgages under their own brand. It also offers a common data foundation covering pricing, origination, due diligence and risk management, AI-driven agentic underwriting, and a link to institutional capital allocators. Borrowers are served through a loan servicing portal. Vontive publishes no public API or developer documentation.
image: https://cdn.prod.website-files.com/6ab38953cbc540cb31b0e2a2/6ab3acdf6330b5fb55df8068_OpenGraphWordMark.jpg
layout: provider
modified: '2026-12-24'
name: Vontive
nav: Providers
network: true
overview: 'Vontive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Lending, Mortgage, and Fintech.


  Vontive''s developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
plans:
- name: Vontive Plans Pricing
  plan_count: 0
  slug: vontive-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Vontive Rate Limits
  slug: vontive-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.66
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vontive Domain Security
  slug: vontive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vontive Vulnerability Disclosure
  slug: vontive-vulnerability-disclosure
  summary_line: no policy recorded
slug: vontive
tags:
- Company
- Real Estate
- Lending
- Mortgage
- Fintech
- Underwriting
- Capital Markets
website: https://www.vontive.com/
---
