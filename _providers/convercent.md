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
api_count: 1
apis:
- description: OData v4/v5 data-services API exposing Convercent compliance data (case management, campaigns, policy attestations, course completions) for BI and reporting tools. Authenticated with HTTP Basic; acces
  name: Convercent OData Data Services
  slug: convercent-odata-data-services
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/convercent/hosts/convercent-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/convercent-hosts.yml
- group: other
  href: https://artifacts.apis.io/convercent/vendors/convercent-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/convercent-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.convercent.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.convercent.com/industries/media
- group: company
  title: ''
  type: Blog
  url: https://www.convercent.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Convercent
- group: company
  title: ''
  type: Website
  url: https://www.convercent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.convercent.com/hc/en-us/articles/205259429-Convercent-OData-
- group: operate
  title: ''
  type: Support
  url: https://converge.convercent.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.convercent.com/
- group: start
  title: ''
  type: Login
  url: https://app.convercent.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.convercent.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.convercent.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.convercent.com/legal
- group: auth
  title: ''
  type: Compliance
  url: https://www.convercent.com/products/gdpr
- group: auth
  href: https://artifacts.apis.io/convercent/authentication/convercent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convercent-authentication.yml
- group: design
  href: https://artifacts.apis.io/convercent/conventions/convercent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convercent-conventions.yml
- group: design
  href: https://artifacts.apis.io/convercent/conformance/convercent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convercent-conformance.yml
- group: design
  href: https://artifacts.apis.io/convercent/lifecycle/convercent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/convercent-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/convercent/security/convercent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convercent-domain-security.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://support.convercent.com/mcp
  - status: 403
    url: https://status.convercent.com/mcp
  - status: 200
    url: https://www.convercent.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Convercent (now "Convercent by OneTrust") is an enterprise ethics and compliance GRC SaaS platform providing case and helpline management, policy management and attestations, compliance training and learning, campaigns, disclosures, and an interactive code of conduct. Acquired by OneTrust in 2021, its customer base is being migrated to EQS Group. Convercent exposes compliance reporting data through an OData data-services API (v4/v5) covering case management, campaigns, policy attestations, and course completions, authenticated with HTTP Basic and intended for administrators/moderators to connect BI and reporting tools.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/convercent.png
layout: provider
modified: '2026-07-18'
name: Convercent
nav: Providers
network: true
overview: 'Convercent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Compliance, Governance Risk and Compliance, and Ethics.


  Convercent''s developer surface includes pricing, engineering blog, documentation, support, authentication, and 15 more developer resources.'
random_paper: 39
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 27.6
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/convercent/convercent-2026-07-25T210346.png
security:
- kind: authentication
  name: Convercent Authentication
  slug: convercent-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Convercent Domain Security
  slug: convercent-domain-security
  summary_line: TLSv1.3 · DMARC
slug: convercent
tags:
- Company
- Software-as-a-Service
- Compliance
- Governance Risk and Compliance
- Ethics
- Case Management
- OData
- Reporting
website: https://www.convercent.com/
---
