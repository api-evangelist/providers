---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/unchained-capital-com/plans/unchained-capital-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unchained-capital-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/unchained-capital-com/authentication/unchained-capital-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unchained-capital-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/unchained-capital-com/llms/unchained-capital-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unchained-capital-com-llms.txt
- group: other
  href: https://artifacts.apis.io/unchained-capital-com/hosts/unchained-capital-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unchained-capital-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unchained-capital-com/vendors/unchained-capital-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unchained-capital-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.unchained.com/trust
- group: auth
  title: ''
  type: Security
  url: https://www.unchained.com/blog-tag/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unchained-capital
- group: start
  title: ''
  type: GettingStarted
  url: https://help.unchained.com/what-can-i-expect-from-my-concierge-onboarding
- group: docs
  title: ''
  type: Documentation
  url: https://help.unchained.com/
- group: auth
  href: https://artifacts.apis.io/unchained-capital-com/security/unchained-capital-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unchained-capital-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unchained-capital.com
- group: company
  title: ''
  type: Blog
  url: https://www.unchained.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unchained.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unchained.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unchained.com/privacy
- group: commercial
  href: https://artifacts.apis.io/unchained-capital-com/terms/unchained-capital-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unchained-capital-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unchained-capital-com/privacy/unchained-capital-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unchained-capital-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unchained-capital-com/eligibility/unchained-capital-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unchained-capital-com-eligibility.yml
coverage:
  checked: '2026-10-29'
  detail: Docs at https://help.unchained.com render via JavaScript and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.unchained.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Unchained Capital provides Bitcoin financial services, offering collaborative custody, vaults, trust services, and investment products for individuals and institutions. Their platform includes personal vaults, signature premium services, Bitcoin IRA, loans, donor‑advised funds, and wealth advisory, aiming to make secure Bitcoin ownership accessible and manageable for families and fiduciaries.
layout: provider
modified: '2026-10-29'
name: Unchained Capital
nav: Providers
network: true
overview: 'Unchained Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Financial Services, Custody, Investment, and Trust.


  Unchained Capital''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Unchained Capital Plans Pricing
  plan_count: 13
  slug: unchained-capital-com-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.35
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unchained-capital-com/unchained-capital-com-2026-11-03T145408.png
security:
- kind: authentication
  name: Unchained Capital Authentication
  slug: unchained-capital-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Unchained Capital Domain Security
  slug: unchained-capital-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: unchained-capital-com
tags:
- Bitcoin
- Financial Services
- Custody
- Investment
- Trust
website: https://unchained-capital.com
---
