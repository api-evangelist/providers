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
- description: REST API behind the Tractian platform, used for ERP, BI, and business-system integrations alongside native SQL access and prebuilt connectors. The API host is live (public health endpoint reporting v1
  name: Tractian Platform API
  slug: tractian-platform-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/tractian/security/tractian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tractian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tractian.com/en
- group: company
  title: ''
  type: Blog
  url: https://tractian.com/en/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://tractian.com/en/blog/categories/releases
- group: operate
  href: https://artifacts.apis.io/tractian/changelog/tractian-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tractian-changelog.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tractian
- group: operate
  title: ''
  type: Support
  url: https://tractian.com/en/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://tractian.com/en/solutions/cmms/pricing
- group: start
  title: ''
  type: Login
  url: https://app.tractian.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tractian.com/en/master-license
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tractian.com/en/policies/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tractian.com
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://tractian.com/en/service-level-agreement
- group: auth
  href: https://artifacts.apis.io/tractian/security/tractian-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tractian-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tractian.com/
- group: design
  href: https://artifacts.apis.io/tractian/conformance/tractian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tractian-conformance.yml
- group: design
  href: https://artifacts.apis.io/tractian/lifecycle/tractian-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tractian-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tractian/well-known/tractian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tractian-well-known.yml
- group: build
  href: https://artifacts.apis.io/tractian/packages/tractian-packages.yml
  title: ''
  type: Packages
  url: packages/tractian-packages.yml
- group: agent
  href: https://artifacts.apis.io/tractian/llms/tractian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tractian-llms.txt
- group: other
  href: https://artifacts.apis.io/tractian/privacy/tractian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tractian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tractian/compliance/tractian-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tractian-compliance.yml
created: '2026-07-17'
description: Tractian is a machine intelligence company providing condition monitoring, asset performance management, and predictive maintenance for industrial operations. Smart Trac sensors capture real-time vibration, temperature, and energy data over LTE; patented AI analytics auto-diagnose over 75 failure modes, predict failures, and prescribe actions; and the Tractian CMMS manages work orders, spare parts inventory, maintenance scheduling, and maintenance KPI reporting. The platform integrates with ERPs, BI tools, and fleet systems through native SQL access, prebuilt connectors, and REST APIs, and is FedRAMP High authorized, SOC 2 Type II compliant, and ISO 27001 certified.
image: https://avatars.githubusercontent.com/u/63681035
layout: provider
modified: '2026-07-21'
name: Tractian
nav: Providers
network: true
overview: 'Tractian is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Condition Monitoring, Predictive Maintenance, CMMS, Asset Management, and Industrial IoT.


  Tractian''s developer surface includes engineering blog, changelog, support, pricing, and 18 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 13.2
      score: 17.8
      weight: 0.15
    base: 26.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 27.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tractian/tractian-2026-09-02T164038.png
security:
- kind: domain-security
  name: Tractian Domain Security
  slug: tractian-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Tractian Trust Center
  slug: tractian-trust-center
  summary_line: FedRAMP High, SOC 2 Type II, ISO 27001
slug: tractian
tags:
- Condition Monitoring
- Predictive Maintenance
- CMMS
- Asset Management
- Industrial IoT
- Sensors
- Energy Monitoring
- Manufacturing
website: https://tractian.com/en
---
