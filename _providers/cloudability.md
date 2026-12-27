---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The Cloudability v3 API is the modern REST interface for the platform. It exposes resource-oriented endpoints for reporting, dimensions and metrics, business mappings, anomalies, rightsizing recommend
  name: Cloudability API v3
  slug: api-v3
- description: The legacy v1 API remains available for older integrations covering cost reporting and dimensions. Apptio recommends migrating to v3 for new integrations. v1 uses an api_key query parameter for authen
  name: Cloudability API v1 (Legacy)
  slug: api-v1
- description: The Reporting endpoints under v3 build cost-and-usage queries against Cloudability's normalized billing dataset. Callers select metrics (unblended cost, amortized cost, usage_quantity), dimensions (ve
  name: Cloudability Reporting API
  slug: reporting
- description: 'Business Mappings define rule-based dimensions that allocate spend to cost centers, products, environments, or applications. The API lets callers list, create, update and delete mappings, manage rule '
  name: Cloudability Business Mappings API
  slug: business-mappings
- description: The Rightsizing API surfaces machine-learning generated downsizing, modernization and termination recommendations for AWS EC2, RDS, EBS, Azure VMs and disks, and Google Compute Engine instances, inclu
  name: Cloudability Rightsizing Recommendations API
  slug: rightsizing
- description: The Anomalies API exposes detected cost anomalies on dimensions such as service, account, and business mapping. Callers can query open anomalies, retrieve baseline / actual cost deltas, classify anoma
  name: Cloudability Anomaly Detection API
  slug: anomalies
- description: The Vendor Credentials API manages connections to AWS payer accounts, Azure billing scopes, GCP billing projects, OCI tenancies and other cloud vendors. It supports listing existing credentials, valid
  name: Cloudability Vendor Credentials API
  slug: vendor-credentials
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/cloudability/hosts/cloudability-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudability-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudability/integrations/cloudability-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudability-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudability/vendors/cloudability-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudability-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.apptio.com/company/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.apptio.com/company/leadership/
- group: auth
  href: https://artifacts.apis.io/cloudability/security/cloudability-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudability-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apptio.com/products/cloudability/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/cloudability-commercial/cloudability-premium/saas
- group: build
  title: ''
  type: GitHub
  url: https://github.com/cloudability
- group: learn
  title: ''
  type: Training
  url: https://education.apptio.com/courses/ibm-cloudability-api
- group: design
  href: https://artifacts.apis.io/cloudability/json-ld/cloudability-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloudability-context.jsonld
- group: design
  href: https://artifacts.apis.io/cloudability/rules/cloudability-rules.yml
  title: ''
  type: Spectral
  url: rules/cloudability-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.apptio.com/company/partners/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ibm.com/docs/en/cloudability-commercial
- group: docs
  title: ''
  type: APIReference
  url: https://www.ibm.com/docs/en/cloudability-commercial/cloudability-premium/saas?topic=cloudability-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ibm.com/docs/en/cloudability-commercial/cloudability-premium/saas?topic=api-getting-started-cloudability-v3
- group: build
  title: ''
  type: Postman
  url: https://github.com/IBM/Apptio-Tools/tree/main/cloudability/postman-collection
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudability
- group: operate
  title: ''
  type: Support
  url: https://www.ibm.com/support/pages/node/7032143
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.ibm.com/community/user/groups/community-home?CommunityKey=15c0e07d-35c0-49de-a84b-019253d13376
- group: company
  title: ''
  type: Blog
  url: https://www.apptio.com/blog/
- group: operate
  title: ''
  type: Roadmap
  url: https://automation-management.ideas.ibm.com/?project=CLOUDY
- group: start
  title: ''
  type: SignUp
  url: https://frontdoor.apptio.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ibm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apptio.com/company/data-privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudability.com/
- group: build
  href: https://artifacts.apis.io/cloudability/packages/cloudability-packages.yml
  title: ''
  type: Packages
  url: packages/cloudability-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudability/packages/cloudability-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudability-packages.yml
- group: agent
  href: https://artifacts.apis.io/cloudability/well-known/cloudability-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudability-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cloudability/well-known/cloudability-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cloudability-security.txt
- group: auth
  href: https://artifacts.apis.io/cloudability/security/cloudability-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cloudability-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudability/security/cloudability-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cloudability-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cloudability/security/cloudability-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cloudability-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cloudability/security/cloudability-trust-center.yml
  title: ''
  type: Compliance
  url: security/cloudability-trust-center.yml
- group: design
  href: https://artifacts.apis.io/cloudability/conformance/cloudability-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudability-conformance.yml
- group: auth
  href: https://artifacts.apis.io/cloudability/authentication/cloudability-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudability-authentication.yml
- group: design
  href: https://artifacts.apis.io/cloudability/conventions/cloudability-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudability-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudability/errors/cloudability-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudability-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cloudability/lifecycle/cloudability-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudability-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cloudability/lifecycle/cloudability-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cloudability-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cloudability/changelog/cloudability-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudability-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/cloudability/plans/cloudability-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudability-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudability/rate-limits/cloudability-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudability-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudability/finops/cloudability-finops.yml
  title: ''
  type: FinOps
  url: finops/cloudability-finops.yml
- group: agent
  href: https://artifacts.apis.io/cloudability/mcp/cloudability-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cloudability-mcp.yml
- group: design
  href: https://artifacts.apis.io/cloudability/data-model/cloudability-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudability-data-model.yml
created: '2026-03-27'
description: Cloudability (an IBM Apptio product) is a cloud cost management and FinOps platform providing cost visibility, optimization recommendations, anomaly detection, and governance across AWS, Azure, Google Cloud, and other multi-cloud environments. The Cloudability API v3 is REST-oriented with JSON responses, HTTP basic authentication using an API token, cursor-style limit/offset pagination, and operations for reporting, business mappings, rightsizing recommendations, anomalies, vendor credentials, and views.
finops:
- has_sources: true
  method: derived
  name: Cloudability Finops
  primary_unit: ''
  service_category: ''
  slug: cloudability-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudability.png
jsonld:
- class_count: 0
  name: Cloudability Context
  property_count: 7
  slug: cloudability-context
layout: provider
modified: '2026-09-05'
name: Cloudability
nav: Providers
network: true
overview: 'Cloudability is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including API v3, and 6 more. Tagged areas include Cloud Cost Management, Cost Optimization, FinOps, Multi-Cloud, and Recommendations.


  The Cloudability catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cloudability''s developer surface includes documentation, GitHub presence, training material, API reference, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: Cloudability Plans Pricing
  plan_count: 0
  slug: cloudability-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Cloudability Rate Limits
  slug: cloudability-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Cloudability API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 6
  slug: cloudability-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 43.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.29
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 7.9
    developer_ergonomics: 67.4
    discoverability: 85.7
    operational_transparency: 54.8
  previous_composite: 46.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudability/cloudability-2026-06-20T174542.png
security:
- kind: authentication
  name: Cloudability Authentication
  slug: cloudability-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cloudability Domain Security
  slug: cloudability-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cloudability Vulnerability Disclosure
  slug: cloudability-vulnerability-disclosure
  summary_line: Hackerone · security.txt
- kind: trust-center
  name: Cloudability Trust Center
  slug: cloudability-trust-center
  summary_line: SOC 2 Type II, ISO/IEC 27001:2013, FedRAMP, Cloud Security Alliance STAR Level One, EU GDPR, CCPA, EU-US Privacy Shield
slug: cloudability
tags:
- Cloud Cost Management
- Cost Optimization
- FinOps
- Multi-Cloud
- Recommendations
- Reporting
website: https://www.apptio.com/products/cloudability/
---
