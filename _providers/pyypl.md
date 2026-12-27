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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pyypl/well-known/pyypl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pyypl-well-known.yml
- group: other
  href: https://artifacts.apis.io/pyypl/hosts/pyypl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pyypl-hosts.yml
- group: other
  href: https://artifacts.apis.io/pyypl/vendors/pyypl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pyypl-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pyypl.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.pyypl.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pyypl.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.pyypl.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pyypl
- group: auth
  href: https://artifacts.apis.io/pyypl/security/pyypl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyypl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pyypl.com
coverage:
  checked: '2026-12-24'
  detail: No public developer program or API documentation was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.pyypl.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Pyypl provides a fintech platform offering a prepaid Visa card that can be obtained quickly without traditional banking requirements. Users can load money, spend globally, and manage their balance via a mobile app. The service emphasizes low barriers to entry, no minimum balance, and rapid onboarding, targeting underserved markets and travelers needing flexible, internationally accepted payment solutions.
image: https://cdn.prod.website-files.com/62678d080004224880fc1fa0/65231033897d572885519fdf_pyypl_brand_identity.svg
layout: provider
modified: '2026-12-20'
name: Pyypl
nav: Providers
network: true
overview: 'Pyypl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Multi-Currency Wallet, Prepaid Cards, and Cross-Border Payments.


  Pyypl''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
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
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pyypl Domain Security
  slug: pyypl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pyypl
tags:
- Fintech
- Payments
- Multi-Currency Wallet
- Prepaid Cards
- Cross-Border Payments
- Enterprise Infrastructure
- BIN Sponsorship
website: https://www.pyypl.com
---
