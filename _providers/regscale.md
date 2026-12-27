---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The RegScale REST API is the primary programmable surface of the RegScale platform. It is served from each customer's own RegScale tenant under the /api path, authenticated with a JSON Web Token obtai
  name: RegScale REST API
  slug: regscale-rest-api
- description: RegScale exposes a GraphQL endpoint at /graphql on each customer tenant, used by the first-party RegScale CLI for high-volume paginated reads. Queries follow the HotChocolate connection shape - items,
  name: RegScale GraphQL API
  slug: regscale-graphql-api
- description: 'RegScale publishes a gRPC contract library, rs-data, covering three high-volume ingestion services: AssetIngestionService, IssueIngestionService and VulnIngestionService. Each service exposes a unary '
  name: RegScale gRPC Ingestion Services
  slug: regscale-grpc-ingestion
artifact_total: 11
asyncapis:
- description: ''
  name: Regscale Webhooks
  slug: regscale-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://regscale.com/feed/
- group: auth
  href: https://artifacts.apis.io/regscale/security/regscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regscale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regscale.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://regscale.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://regscale.readme.io/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://regscale.readme.io/docs/overview
- group: operate
  title: ''
  type: Support
  url: https://regscale.readme.io/docs/opening-tickets
- group: docs
  title: ''
  type: APIReference
  url: https://regscale.readme.io/reference/regscale-api-documentation
- group: company
  title: ''
  type: Blog
  url: https://regscale.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RegScale
- group: commercial
  title: ''
  type: TermsOfService
  url: https://regscale.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regscale.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://regscale.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.regscale.com/
- group: auth
  title: ''
  type: Compliance
  url: https://regscale.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://regscale.readme.io/changelog
- group: build
  href: https://artifacts.apis.io/regscale/packages/regscale-packages.yml
  title: ''
  type: Packages
  url: packages/regscale-packages.yml
- group: build
  href: https://artifacts.apis.io/regscale/packages/regscale-packages.yml
  title: ''
  type: SDKs
  url: packages/regscale-packages.yml
- group: build
  href: https://artifacts.apis.io/regscale/cli/regscale-cli.yml
  title: ''
  type: CLI
  url: cli/regscale-cli.yml
- group: agent
  href: https://artifacts.apis.io/regscale/llms/regscale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/regscale-llms.txt
- group: design
  href: https://artifacts.apis.io/regscale/conformance/regscale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/regscale-conformance.yml
- group: auth
  href: https://artifacts.apis.io/regscale/authentication/regscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/regscale-authentication.yml
- group: design
  href: https://artifacts.apis.io/regscale/conventions/regscale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/regscale-conventions.yml
- group: design
  href: https://artifacts.apis.io/regscale/data-model/regscale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/regscale-data-model.yml
- group: design
  href: https://artifacts.apis.io/regscale/lifecycle/regscale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/regscale-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/regscale/changelog/regscale-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/regscale-changelog.yml
- group: operate
  href: https://artifacts.apis.io/regscale/rate-limits/regscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/regscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/regscale/plans/regscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/regscale-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/regscale/security/regscale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/regscale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/regscale/security/regscale-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/regscale-trust-center.yml
- group: design
  href: https://artifacts.apis.io/regscale/conventions/regscale-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/regscale-conventions.yml
- group: other
  href: https://artifacts.apis.io/regscale/grpc/regscale-asset-service.proto
  title: ''
  type: Protobuf
  url: grpc/regscale-asset-service.proto
- group: design
  title: ''
  type: Webhooks
  url: https://regscale.readme.io/docs/webhooks
- group: commercial
  href: https://artifacts.apis.io/regscale/terms/regscale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/regscale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/regscale/privacy/regscale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/regscale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/regscale/compliance/regscale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/regscale-compliance.yml
- group: other
  href: https://artifacts.apis.io/regscale/eligibility/regscale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/regscale-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/regscale/data-license/regscale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/regscale-data-license.yml
created: '2026-08-26'
description: 'RegScale is a Continuous Controls Monitoring (CCM) and compliance-automation company whose cloud-native, OSCAL-native GRC platform keeps organizations continuously audit-ready by turning compliance documentation into living, machine-readable data. The platform ships as a customer-tenanted deployment (SaaS, hybrid, or on-premises) and exposes its data through three programmable surfaces: a JWT-authenticated REST API under /api, a HotChocolate-style GraphQL endpoint at /graphql, and a published gRPC contract library (rs-data) covering asset, issue and vulnerability ingestion. RegScale also publishes a first-party Python CLI/SDK (regscale-cli) that doubles as an integration framework for 70+ scanners, cloud providers and ITSM tools, and holds FedRAMP High, SOC 2 Type 2, ISO 27001:2022, TX-RAMP Level 2 and CSA STAR credentials.'
finops:
- has_sources: true
  method: derived
  name: RegScale Finops
  primary_unit: ''
  service_category: ''
  slug: regscale-finops
  template: true
image: https://regscale.com/wp-content/uploads/2024/04/cropped-Regscale-Favicon-192x192.png
layout: provider
modified: '2026-10-06'
name: RegScale
nav: Providers
network: true
overview: 'RegScale is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Governance Risk and Compliance, Continuous Controls Monitoring, and Security.


  The RegScale catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  RegScale''s developer surface includes documentation, getting-started guide, support, API reference, engineering blog, changelog, CLI, and 31 more developer resources.'
plans:
- name: RegScale Plans Pricing
  plan_count: 0
  slug: regscale-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: RegScale Rate Limits
  slug: regscale-rate-limits
score:
  band: developing
  composite: 50.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 13.3
      score: 44.1
      weight: 0.15
    base: 45.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.15
  coverage:
    artifact_dirs: 29
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 65.1
    discoverability: 78.6
    operational_transparency: 35.7
  previous_composite: 50.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/regscale/regscale-2026-09-02T153250.png
security:
- kind: authentication
  name: RegScale Authentication
  slug: regscale-authentication
  summary_line: http/oauth2/openIdConnect/saml · 4 schemes
- kind: domain-security
  name: RegScale Domain Security
  slug: regscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RegScale Vulnerability Disclosure
  slug: regscale-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: RegScale Trust Center
  slug: regscale-trust-center
  summary_line: FedRAMP High, SOC 2 Type 2, ISO 27001:2022, TX-RAMP Level 2, CSA STAR Level 1, CSA STAR Valid-AI-ted, DoD IL5 (in process), HIPAA, GDPR
slug: regscale
tags:
- Company
- Compliance
- Governance Risk and Compliance
- Continuous Controls Monitoring
- Security
- FedRAMP
- OSCAL
- Risk Management
- Audit
- Compliance as Code
- Vulnerability Management
- Government
website: https://regscale.com/
---
