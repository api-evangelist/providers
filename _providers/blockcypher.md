---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
  href: https://artifacts.apis.io/blockcypher/plans/blockcypher-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockcypher-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/blockcypher/authentication/blockcypher-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockcypher-authentication.yml
- group: design
  href: https://artifacts.apis.io/blockcypher/conformance/blockcypher-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockcypher-conformance.yml
- group: other
  href: https://artifacts.apis.io/blockcypher/hosts/blockcypher-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blockcypher-hosts.yml
- group: other
  href: https://artifacts.apis.io/blockcypher/vendors/blockcypher-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blockcypher-vendors.yml
- group: build
  href: https://artifacts.apis.io/blockcypher/packages/blockcypher-packages.yml
  title: ''
  type: SDKs
  url: packages/blockcypher-packages.yml
- group: build
  href: https://artifacts.apis.io/blockcypher/packages/blockcypher-packages.yml
  title: ''
  type: Packages
  url: packages/blockcypher-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blockcypher.com/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blockcypher.com/privacy-policy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blockcypher.com/pricing.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blockcypher
- group: company
  title: ''
  type: Blog
  url: https://blog.blockcypher.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.blockcypher.com/getting-started.html
- group: auth
  href: https://artifacts.apis.io/blockcypher/security/blockcypher-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockcypher-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blockcypher.com
- group: commercial
  href: https://artifacts.apis.io/blockcypher/terms/blockcypher-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blockcypher-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blockcypher/privacy/blockcypher-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blockcypher-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blockcypher/eligibility/blockcypher-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blockcypher-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blockcypher/data-license/blockcypher-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blockcypher-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Documentation provides code examples but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.blockcypher.com/dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: 'BlockCypher is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by nea) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-22'
name: BlockCypher
nav: Providers
network: true
overview: 'BlockCypher is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Infrastructure, and Enterprise.


  BlockCypher''s developer surface includes authentication, pricing, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: BlockCypher Plans Pricing
  plan_count: 3
  slug: blockcypher-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 24.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.47
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 12.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 26.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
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
screenshot: https://apis.io/screenshots/blockcypher/blockcypher-2026-11-03T122107.png
security:
- kind: authentication
  name: BlockCypher Authentication
  slug: blockcypher-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BlockCypher Domain Security
  slug: blockcypher-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blockcypher
tags:
- Blockchain
- Infrastructure
- Enterprise
website: https://www.blockcypher.com
---
