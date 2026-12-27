---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/lucidity/changelog/lucidity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lucidity-changelog.yml
- group: auth
  href: https://artifacts.apis.io/lucidity/authentication/lucidity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lucidity-authentication.yml
- group: design
  href: https://artifacts.apis.io/lucidity/conformance/lucidity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lucidity-conformance.yml
- group: other
  href: https://artifacts.apis.io/lucidity/hosts/lucidity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucidity-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucidity/vendors/lucidity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lucidity-vendors.yml
- group: build
  href: https://artifacts.apis.io/lucidity/packages/lucidity-packages.yml
  title: ''
  type: SDKs
  url: packages/lucidity-packages.yml
- group: build
  href: https://artifacts.apis.io/lucidity/packages/lucidity-packages.yml
  title: ''
  type: Packages
  url: packages/lucidity-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lucidity.io/terms-and-conditions-qwilr-0
- group: operate
  title: ''
  type: Support
  url: https://www.lucidity.io/contact-support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.lucidity.io/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lucidity.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lucidity.io/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.lucidity.io/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lucidity.io/onboarding-packages-enterprise
- group: auth
  href: https://artifacts.apis.io/lucidity/security/lucidity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucidity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lucidity.io/
coverage:
  checked: '2026-12-06'
  detail: No machine‑readable API specification was found on the provider's site.
  evidence:
  - status: 200
    url: https://www.lucidity.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lucidity provides cloud‑based health, safety and environmental (HSEQ) software solutions for industries such as construction, mining, manufacturing, government and energy. The platform, now part of Ideagen, offers digital forms, incident management, risk assessment, contractor safety, asset management and compliance tools, helping organisations digitise and streamline workplace safety processes. Lucidity’s solutions are delivered via a SaaS model with mobile apps and integrations for ISO compliance, data security and business intelligence.
image: https://www.lucidity.io/hubfs/Website%20Page%20Feature%20Image-2.png
layout: provider
modified: '2026-12-06'
name: Lucidity
nav: Providers
network: true
overview: 'Lucidity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Safety, Software, and Software-as-a-Service.


  Lucidity''s developer surface includes changelog, authentication, support, getting-started guide, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 12.1
      score: 17.8
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 50.0
    operational_transparency: 28.6
  previous_composite: 22.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucidity/lucidity-2026-12-08T225501.png
security:
- kind: authentication
  name: Lucidity Authentication
  slug: lucidity-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Lucidity Domain Security
  slug: lucidity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lucidity
tags:
- Company
- Health
- Safety
- Software
- Software-as-a-Service
website: https://www.lucidity.io/
---
