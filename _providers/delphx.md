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
  href: https://artifacts.apis.io/delphx/hosts/delphx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delphx-hosts.yml
- group: other
  href: https://artifacts.apis.io/delphx/vendors/delphx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delphx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.delphx.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delphx.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.delphx.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.delphx.com/blog
- group: auth
  href: https://artifacts.apis.io/delphx/security/delphx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delphx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.delphx.com
- group: commercial
  href: https://artifacts.apis.io/delphx/terms/delphx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delphx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delphx/privacy/delphx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delphx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delphx/eligibility/delphx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delphx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/delphx/ai-preferences/delphx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/delphx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/delphx/data-license/delphx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/delphx-data-license.yml
coverage:
  checked: '2026-10-23'
  detail: The Delphx website provides no developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://www.delphx.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Delphx is a publicly traded fintech company building a better credit market through risk diffusion. It offers structured credit solutions, private placements, and crypto‑currency structured products, providing institutions and corporates transparent, hedged investment opportunities. The firm focuses on optimizing fixed‑income portfolio returns and bridging market gaps with innovative credit rating securities and bespoke financing services.
image: https://cdn.prod.website-files.com/68121fa3c12b45a8493f8550/686c0a430e6d05bf7a9aa228_unnamed%20(1).png
layout: provider
modified: '2026-10-22'
name: Delphx
nav: Providers
network: true
overview: 'Delphx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Structured-Credit, Cryptocurrency, and Capital Markets.


  Delphx''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.85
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/delphx/delphx-2026-11-03T130507.png
security:
- kind: domain-security
  name: Delphx Domain Security
  slug: delphx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: delphx
tags:
- Company
- Fintech
- Structured-Credit
- Cryptocurrency
- Capital Markets
website: https://www.delphx.com
---
