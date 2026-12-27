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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token-authenticated JSON API for the Parsable Connected Worker platform. All calls are HTTP POSTs to https://api.parsable.net/api/<MODULE> carrying a `{ "method", "arguments" }` envelope and an Author
  name: Parsable Connected Worker API
  slug: parsable-connected-worker-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/parsable/security/parsable-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parsable-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://parsable.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.parsable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.parsable.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.parsable.com/
- group: other
  title: ''
  type: Product
  url: https://parsable.com/product/
- group: start
  title: ''
  type: Login
  url: https://go.parsable.com/login
- group: start
  title: ''
  type: SignUp
  url: https://parsable.com/get-demo/
- group: operate
  title: ''
  type: Support
  url: https://parsable.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://parsable.com/parsable-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://parsable.com/parsable-blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parsable
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parsable.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://parsable.com/compliance/
- group: operate
  title: ''
  type: StatusPage
  url: https://parsable.statuspage.io
- group: auth
  href: https://artifacts.apis.io/parsable/authentication/parsable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parsable-authentication.yml
- group: design
  href: https://artifacts.apis.io/parsable/conventions/parsable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parsable-conventions.yml
- group: design
  href: https://artifacts.apis.io/parsable/errors/parsable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parsable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parsable/lifecycle/parsable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parsable-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/parsable/conformance/parsable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parsable-conformance.yml
- group: build
  href: https://artifacts.apis.io/parsable/cli/parsable-cli.yml
  title: ''
  type: CLI
  url: cli/parsable-cli.yml
- group: build
  href: https://artifacts.apis.io/parsable/packages/parsable-packages.yml
  title: ''
  type: Packages
  url: packages/parsable-packages.yml
- group: build
  href: https://artifacts.apis.io/parsable/packages/parsable-packages.yml
  title: ''
  type: SDKs
  url: packages/parsable-packages.yml
- group: auth
  href: https://artifacts.apis.io/parsable/security/parsable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsable-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/parsable/llms/parsable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsable-llms.txt
- group: other
  href: https://artifacts.apis.io/parsable/privacy/parsable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parsable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parsable/compliance/parsable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/parsable-compliance.yml
created: '2026-07-17'
description: Parsable is a Connected Worker platform for manufacturing and industrial operations. Its mobile-first software replaces paper-based standard operating procedures with digital work instructions, guiding frontline workers through audits, inspections, maintenance, safety, quality, and production workflows while capturing real-time execution data. The platform surfaces analytics and insights that help enterprises like Coca-Cola, Grupo Bimbo, and other global CPG and industrial manufacturers reduce downtime, standardize processes, and drive continuous improvement. Parsable exposes a token-authenticated JSON API (api.parsable.net) organized into 17 modules for jobs, templates, field data, messaging, reporting, and analytics, plus an oclif-based command-line tool (parsable-cli) for administration and data integration. Originally founded as Wearable Intelligence, Parsable is headquartered in Lincoln, RI.
image: https://parsable.com/wp-content/uploads/2021/03/parsable-logo.png
layout: provider
modified: '2026-07-20'
name: Parsable
nav: Providers
network: true
overview: 'Parsable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Connected Worker, Manufacturing, Industrial, and Digital Work Instructions.


  Parsable''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, CLI, and 20 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 25.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 25.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parsable/parsable-2026-08-07T191451.png
security:
- kind: authentication
  name: Parsable Authentication
  slug: parsable-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Parsable Domain Security
  slug: parsable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parsable Trust Center
  slug: parsable-trust-center
  summary_line: SOC 2, GDPR
slug: parsable
tags:
- Company
- Connected Worker
- Manufacturing
- Industrial
- Digital Work Instructions
- Frontline Operations
- Workflows
- Analytics
website: https://parsable.com
---
