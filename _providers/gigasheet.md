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
api_count: 1
apis:
- description: API for Gigasheet providing data access for rates, providers, and analytics.
  name: Gigasheet API
  slug: gigasheet-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://gigasheet.com/security
- group: other
  href: https://artifacts.apis.io/gigasheet/hosts/gigasheet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigasheet-hosts.yml
- group: other
  href: https://artifacts.apis.io/gigasheet/vendors/gigasheet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigasheet-vendors.yml
- group: build
  href: https://artifacts.apis.io/gigasheet/packages/gigasheet-packages.yml
  title: ''
  type: SDKs
  url: packages/gigasheet-packages.yml
- group: build
  href: https://artifacts.apis.io/gigasheet/packages/gigasheet-packages.yml
  title: ''
  type: Packages
  url: packages/gigasheet-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gigasheet.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.gigasheet.com/support/home
- group: start
  title: ''
  type: SignUp
  url: https://www.gigasheet.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://gigasheet.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gigasheet.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gigasheet.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.gigasheet.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://gigasheet.readme.io/reference/intro/getting-started
- group: auth
  href: https://artifacts.apis.io/gigasheet/security/gigasheet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gigasheet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gigasheet/security/gigasheet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gigasheet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gigasheet/security/gigasheet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigasheet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigasheet.com
coverage:
  checked: '2026-12-02'
  detail: Documentation provides API reference pages but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract files were found.
  evidence:
  - status: 200
    url: https://gigasheet.readme.io/reference/intro/getting-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gigasheet is an AI‑native healthcare intelligence company that transforms pricing and provider data into actionable insights. By aggregating and standardizing nationwide negotiated rates, provider backgrounds, and market benchmarks, Gigasheet enables healthcare organizations to lower costs, improve network decisions, and enhance transparency. The platform offers APIs for custom rate calculations, data exploration, and integration into enterprise workflows, supporting providers, payers, insurers, and self‑insurance groups.
image: https://cdn.prod.website-files.com/63c856d789d2ff615b5e9733/691cbd174602df62dd0ca32f_Gigasheet%20Healthcare%20Market%20Intelligence%20(1).png
layout: provider
modified: '2026-12-02'
name: Gigasheet
nav: Providers
network: true
overview: 'Gigasheet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Data, Transparency, and Artificial Intelligence.


  Gigasheet''s developer surface includes support, signup flow, pricing, engineering blog, API reference, and 12 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 12.1
      score: 21.8
      weight: 0.15
    base: 19.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.4
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gigasheet/gigasheet-2026-12-08T212335.png
security:
- kind: domain-security
  name: Gigasheet Domain Security
  slug: gigasheet-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gigasheet Vulnerability Disclosure
  slug: gigasheet-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Gigasheet Trust Center
  slug: gigasheet-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR, FIPS 140
slug: gigasheet
tags:
- Healthcare
- Data
- Transparency
- Artificial Intelligence
website: https://gigasheet.com
---
