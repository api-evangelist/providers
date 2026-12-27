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
  href: https://artifacts.apis.io/cascadedebt-com/hosts/cascadedebt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cascadedebt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cascadedebt-com/vendors/cascadedebt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cascadedebt-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cascadedebt.com/tos
- group: auth
  title: ''
  type: Security
  url: https://www.cascadedebt.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cascadedebt.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cascadedebt
- group: auth
  href: https://artifacts.apis.io/cascadedebt-com/security/cascadedebt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cascadedebt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cascadedebt.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cascadedebt.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://support.cascadedebt.com/tickets
- group: company
  title: ''
  type: Blog
  url: https://www.cascadedebt.com/insights
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cascadedebt.com
- group: commercial
  href: https://artifacts.apis.io/cascadedebt-com/terms/cascadedebt-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cascadedebt-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cascadedebt-com/privacy/cascadedebt-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cascadedebt-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cascadedebt-com/eligibility/cascadedebt-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cascadedebt-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cascadedebt-com/ai-preferences/cascadedebt-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cascadedebt-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cascadedebt-com/data-license/cascadedebt-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cascadedebt-com-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: The Cascade website serves HTML with JavaScript rendering and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.cascadedebt.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: Cascade Debt provides a precision asset‑based finance platform that streamlines institutional debt access. The web‑based solution simplifies lending processes, offering faster onboarding, transparent terms, and automated workflows for both lenders and borrowers. By leveraging modern technology, Cascade aims to reduce friction in capital markets and empower businesses to secure financing efficiently.
image: https://cdn.prod.website-files.com/66a2515470d3ed7f7117dbea/66c497613fa009537a4c63a0_Cascade%20-%20Rebrand.png
layout: provider
modified: '2026-10-21'
name: Cascade
nav: Providers
network: true
overview: 'Cascade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Asset Based, Lending, and Platform.


  Cascade''s developer surface includes documentation, support, engineering blog, and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cascadedebt-com/cascadedebt-com-2026-11-03T123439.png
security:
- kind: domain-security
  name: Cascade Domain Security
  slug: cascadedebt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cascadedebt-com
tags:
- Company
- Finance
- Asset Based
- Lending
- Platform
website: https://cascadedebt.com
---
