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
- description: API reference not publicly documented
  name: Seamfix API
  slug: seamfix-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/seamfix/llms/seamfix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seamfix-llms.txt
- group: other
  href: https://artifacts.apis.io/seamfix/hosts/seamfix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seamfix-hosts.yml
- group: other
  href: https://artifacts.apis.io/seamfix/vendors/seamfix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seamfix-vendors.yml
- group: build
  href: https://artifacts.apis.io/seamfix/packages/seamfix-packages.yml
  title: ''
  type: SDKs
  url: packages/seamfix-packages.yml
- group: build
  href: https://artifacts.apis.io/seamfix/packages/seamfix-packages.yml
  title: ''
  type: Packages
  url: packages/seamfix-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://seamfix.com/trust/
- group: operate
  title: ''
  type: Support
  url: https://seamfix.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seamfix.com/privacy-policy-3/
- group: company
  title: ''
  type: Newsroom
  url: https://seamfix.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://seamfix.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://seamfix.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seamfix
- group: auth
  href: https://artifacts.apis.io/seamfix/security/seamfix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seamfix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seamfix.com
created: '2026-11-30'
description: Seamfix provides trust infrastructure for processes that cannot afford to be wrong, offering digital identity, verification, and compliance solutions across government, financial services, telecommunications, and workforce sectors. Their platform enables secure contracting, delivery, and governance, operating globally from the United States, United Kingdom, UAE, and multiple African markets.
image: https://seamfix.com/wp-content/themes/seamfix/assets/og/home.png
layout: provider
modified: '2026-11-30'
name: Seamfix
nav: Providers
network: true
overview: 'Seamfix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Identity, Biometrics, KYC, Telecommunications, and Government.


  Seamfix''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.74
      facet: regulatory
      mean: 20.4
      score: 8.8
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 11.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seamfix Domain Security
  slug: seamfix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seamfix
tags:
- Digital Identity
- Biometrics
- KYC
- Telecommunications
- Government
- Regulators
- Enterprise
website: https://seamfix.com
---
