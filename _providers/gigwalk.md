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
  href: https://artifacts.apis.io/gigwalk/hosts/gigwalk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigwalk-hosts.yml
- group: other
  href: https://artifacts.apis.io/gigwalk/vendors/gigwalk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigwalk-vendors.yml
- group: build
  href: https://artifacts.apis.io/gigwalk/packages/gigwalk-packages.yml
  title: ''
  type: SDKs
  url: packages/gigwalk-packages.yml
- group: build
  href: https://artifacts.apis.io/gigwalk/packages/gigwalk-packages.yml
  title: ''
  type: Packages
  url: packages/gigwalk-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gigwalk.com/blog/
- group: auth
  href: https://artifacts.apis.io/gigwalk/security/gigwalk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigwalk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gigwalk.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gigwalk.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gigwalk.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gigwalk.com/terms-of-service/
coverage:
  checked: '2026-12-02'
  detail: The provider's documentation site is HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.gigwalk.com/support/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gigwalk provides a brand intelligence platform that enables businesses to conduct retail audits, mystery shopping, digital experience testing, AI training data collection, safety checks, location surveys, and property inspections. Through its mobile app and web tools, Gigwalk helps brands gather real‑world insights, verify channel execution, and improve customer experiences across industries such as consumer brands, restaurants, insurance, real estate, and software. The platform connects a distributed workforce of gig workers with companies needing on‑ground data, delivering actionable analytics and compliance reporting.
image: https://www.gigwalk.com/wp-content/uploads/2016/02/GigwalkLogo3.png
layout: provider
modified: '2026-12-02'
name: Gigwalk
nav: Providers
network: true
overview: 'Gigwalk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Brand Intelligence, Retail Audits, Market Research, and Mobile App.


  Gigwalk''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigwalk/gigwalk-2026-12-08T212351.png
security:
- kind: domain-security
  name: Gigwalk Domain Security
  slug: gigwalk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gigwalk
tags:
- Company
- Brand Intelligence
- Retail Audits
- Market Research
- Mobile App
website: https://www.gigwalk.com
---
