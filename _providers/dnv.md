---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DNV Agentic Access
  operation_count: 5
  slug: dnv-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: DNV Veracity is an open and secure industry data platform facilitating exchange of datasets, APIs, applications, and insights across maritime, oil and gas, and energy sectors. Veracity APIs enable acc
  name: DNV Veracity Platform API
  slug: dnv-veracity-api
- description: DNV Vessel Register provides access to DNV's public registry of classified vessels including vessel identification, classification status, certificates, and survey history. The register supports fleet
  name: DNV Vessel Register
  slug: dnv-vessel-register-api
- baseURL: https://maritime.dnv.com/api/cs-iacs-customer
  baseurl_source: declared
  description: Classification certificates and survey documents
  name: DNV Certificates API
  slug: dnv-certificates-api
- baseURL: https://maritime.dnv.com/api/cs-iacs-customer
  baseurl_source: declared
  description: Survey schedules and records
  name: DNV Surveys API
  slug: dnv-surveys-api
- baseURL: https://maritime.dnv.com/api/cs-iacs-customer
  baseurl_source: declared
  description: Vessel classification status and information
  name: DNV Vessels API
  slug: dnv-vessels-api
artifact_total: 20
collections:
- collection_type: open
  name: DNV Class Status Certificates API
  slug: open-dnv-certificates-api
- collection_type: open
  name: DNV Class Status API
  slug: open-dnv-class-status
- collection_type: open
  name: DNV Class Status Certificates Surveys API
  slug: open-dnv-surveys-api
- collection_type: open
  name: DNV Class Status Certificates Vessels API
  slug: open-dnv-vessels-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dnv/overview
- group: commercial
  href: https://artifacts.apis.io/dnv/plans/dnv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dnv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dnv/rate-limits/dnv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dnv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dnv/finops/dnv-finops.yml
  title: ''
  type: FinOps
  url: finops/dnv-finops.yml
- group: other
  href: https://artifacts.apis.io/dnv/capabilities/dnv-capability-edges.yml
  title: DNV Business Capability Map
  type: CapabilityMap
  url: capabilities/dnv-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dnv/agentic-access/dnv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dnv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dnv/security/dnv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dnv-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dnv/security/dnv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dnv-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dnv/authentication/dnv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dnv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dnv/scopes/dnv-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dnv-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dnv-opensource
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/det-norske-veritas-dnv-gl-
- group: company
  title: ''
  type: Website
  url: https://www.dnv.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/dnv/refs/heads/main/openapi/dnv-class-status-openapi.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/dnv/refs/heads/main/json-schema/dnv-vessel-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/dnv/refs/heads/main/json-ld/dnv-context.jsonld
- group: start
  title: ''
  type: Portal
  url: https://www.veracity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.veracity.com/docs/section/api-explorer/api-explorer
- group: auth
  title: ''
  type: Authentication
  url: https://maritime.dnv.com/api/cs-iacs-customer
- group: operate
  title: ''
  type: Support
  url: https://help-center.veracity.com/en/
- group: operate
  title: ''
  type: Support
  url: https://support.veracity.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dnv.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dnv.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://vesselregister.dnv.com/vesselregister
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dnv.com/maritime/
- group: commercial
  href: https://artifacts.apis.io/dnv/terms/dnv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dnv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dnv/privacy/dnv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dnv-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/dnv/data-license/dnv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dnv-data-license.yml
description: DNV is a global classification, certification, and assurance provider for the maritime, energy, and industrial sectors. The API portfolio includes the Class Status API for vessel classification data, the Veracity industry data platform, and the public Vessel Register, supporting fleet management, regulatory compliance, and operational analytics workflows.
finops:
- has_sources: true
  method: generated
  name: DNV Finops
  primary_unit: ''
  service_category: Maritime Classification / Data Platform
  slug: dnv-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dnv.png
json_schemas:
- name: DNV Classified Vessel
  property_count: 15
  slug: dnv-vessel
jsonld:
- class_count: 1
  name: Dnv Context
  property_count: 22
  slug: dnv-context
layout: provider
modified: '2026-05-19'
name: DNV
nav: Providers
network: true
overview: 'DNV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Certificates API, Surveys API, Vessels API, and 2 more. Tagged areas include Maritime, Energy, Classification, Vessel, and Data Platform.


  The DNV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DNV''s developer surface includes authentication, developer portal, documentation, support, getting-started guide, and 23 more developer resources.'
plans:
- name: DNV Plans Pricing
  plan_count: 2
  slug: dnv-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: DNV Rate Limits
  slug: dnv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: DNV — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: dnv-jsonschema-spectral-rules
scopes:
- name: DNV Scopes
  scope_count: 1
  slug: dnv-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 48.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 13.2
      score: 34.8
      weight: 0.15
    base: 45.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 9.8
    contract_quality: 64.6
    developer_ergonomics: 54.7
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dnv/dnv-2026-06-20T180105.png
security:
- kind: authentication
  name: DNV Authentication
  slug: dnv-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: DNV Domain Security
  slug: dnv-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DNV Vulnerability Disclosure
  slug: dnv-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dnv
tags:
- Maritime
- Energy
- Classification
- Vessel
- Data Platform
website: https://www.dnv.com/
---
