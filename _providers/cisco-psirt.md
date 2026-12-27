---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cisco PSIRT openVuln API Agentic Access
  operation_count: 30
  slug: cisco-psirt-agentic-access
  summary_line: 30 operations
api_count: 1
apis:
- baseURL: https://apix.cisco.com/security/advisories/v2
  baseurl_source: declared
  description: Current supported API endpoints.
  name: Cisco PSIRT openVuln API Current Endpoints API
  phrasing_intents:
  - id: getAll
    intent: List all published security advisories
    question: What security advisories has Cisco published overall?
  - id: getAllFirstpublished
    intent: List advisories first published in a date range
    question: Which advisories were first published between two dates?
  - id: getAllLastpublished
    intent: List advisories last published in a date range
    question: Which advisories were last published between two dates?
  - id: getAdvisoryByAdvisoryId
    intent: Get a security advisory by ID
    question: How do I look up a security advisory by its advisory ID?
  - id: getCveByCveId
    intent: Get advisories by CVE ID
    question: Which advisories cover a given CVE?
  - id: getBugidByBugId
    intent: Get advisories by bug ID
    question: Which advisories are referenced by a specific bug ID?
  - id: getLatestByNumber
    intent: Get the latest security advisories
    question: What are the most recently published security advisories?
  - id: getSeverityBySeverity
    intent: List advisories by severity
    question: Which advisories have a critical or high severity rating?
  phrasing_ops: 15
  slug: cisco-psirt-current-endpoints-api
- baseURL: https://apix.cisco.com/security/advisories
  baseurl_source: declared
  description: These API endpoints are no longer available. Migrate to current version calls.
  name: Cisco PSIRT openVuln API Obsolete Endpoints API
  phrasing_intents:
  - id: getCvrfAdvisoryByAdvisoryId
    intent: Get a CVRF advisory by ID
    question: Can I fetch a CVRF advisory using its advisory ID?
  - id: getCvrfAll
    intent: List all CVRF advisories
    question: What security advisories have been published?
  - id: getCvrfAllFirstpublished
    intent: List advisories first published in a date range
    question: Which advisories were first published between two dates?
  - id: getCvrfAllLastpublished
    intent: List advisories last published in a date range
    question: Which advisories were last updated between two dates?
  - id: getCvrfCveByCveId
    intent: Get a CVRF advisory by CVE ID
    question: What does the full CVRF advisory look like for a given CVE?
  - id: getCvrfProduct
    intent: List advisories affecting a product
    question: Which advisories affect a particular product?
  - id: getCvrfSeverityBySeverity
    intent: List advisories by severity
    question: Can I see only critical or high-severity advisories?
  - id: getCvrfSeverityBySeverityLastpublished
    intent: List advisories for a severity level by last published date
    question: How many critical or high advisories were published last month?
  phrasing_ops: 10
  slug: cisco-psirt-obsolete-endpoints-api
- baseURL: https://apix.cisco.com/security/advisories
  baseurl_source: declared
  description: The "security/advisories" basepath will be deprecated in the future. These API endpoints have changed with the introduction of v2 basepath. Migrate the below endpoints to current endpoint calls. The b
  name: Cisco PSIRT openVuln API Sunset Endpoints API
  phrasing_intents:
  - id: getIos
    intent: List advisories for an IOS version
    question: Which IOS versions have security advisories?
  - id: getIosxe
    intent: List advisories for an IOS-XE version
    question: Which IOS-XE versions are affected by advisories?
  - id: getAci
    intent: List advisories for an ACI version
    question: Which ACI versions have security advisories?
  - id: getNxos
    intent: List advisories for an NX-OS version
    question: Which NX-OS versions are affected by advisories?
  - id: getNosVersionNosData
    intent: List network operating system versions
    question: What versions exist for each network operating system?
  phrasing_ops: 5
  slug: cisco-psirt-sunset-endpoints-api
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/cisco-psirt/finops/cisco-psirt-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-psirt-finops.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/rules/cisco-psirt-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-psirt-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/json-ld/cisco-psirt-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-psirt-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-psirt/vocabulary/cisco-psirt-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-psirt-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/errors/cisco-psirt-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-psirt-error-codes.yml
- group: other
  href: https://artifacts.apis.io/cisco-psirt/hosts/cisco-psirt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-psirt-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-psirt/vendors/cisco-psirt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-psirt-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.cisco.com/
- group: other
  href: https://artifacts.apis.io/cisco-psirt/capabilities/cisco-psirt-capability-edges.yml
  title: Cisco PSIRT openVuln API Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-psirt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cisco-psirt/agentic-access/cisco-psirt-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-psirt-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-psirt/security/cisco-psirt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-psirt-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-psirt/authentication/cisco-psirt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-psirt-authentication.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/psirt/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/psirt/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/psirt/
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://github.com/CiscoPSIRT/openVulnAPI
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoPSIRT
- group: start
  title: ''
  type: Portal
  url: https://developer.cisco.com/
- group: build
  href: https://artifacts.apis.io/cisco-psirt/packages/cisco-psirt-packages.yml
  title: ''
  type: Packages
  url: packages/cisco-psirt-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-psirt/packages/cisco-psirt-packages.yml
  title: ''
  type: SDKs
  url: packages/cisco-psirt-packages.yml
- group: build
  href: https://artifacts.apis.io/cisco-psirt/cli/cisco-psirt-cli.yml
  title: ''
  type: CLI
  url: cli/cisco-psirt-cli.yml
- group: agent
  href: https://artifacts.apis.io/cisco-psirt/well-known/cisco-psirt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-psirt-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-psirt/well-known/cisco-psirt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-psirt-security.txt
- group: auth
  title: ''
  type: Security
  url: https://sec.cloudapps.cisco.com/security/center/resources/security_vulnerability_policy.html
- group: auth
  href: https://artifacts.apis.io/cisco-psirt/security/cisco-psirt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-psirt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-psirt/security/cisco-psirt-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-psirt-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trustportal.cisco.com/c/r/ctp/home.html
- group: design
  href: https://artifacts.apis.io/cisco-psirt/conformance/cisco-psirt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-psirt-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/lifecycle/cisco-psirt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-psirt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco-psirt/lifecycle/cisco-psirt-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cisco-psirt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cisco-psirt/rate-limits/cisco-psirt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-psirt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-psirt/plans/cisco-psirt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-psirt-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/conventions/cisco-psirt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-psirt-conventions.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/errors/cisco-psirt-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-psirt-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/errors/cisco-psirt-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/cisco-psirt-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cisco-psirt/data-model/cisco-psirt-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-psirt-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cisco-psirt/scopes/cisco-psirt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cisco-psirt-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cisco-psirt/llms/cisco-psirt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-psirt-llms.txt
- group: agent
  href: https://artifacts.apis.io/cisco-psirt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cisco.com/docs/psirt/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.cisco.com/docs/psirt/authentication/
- group: operate
  title: ''
  type: FAQ
  url: https://developer.cisco.com/docs/psirt/faq/
- group: operate
  title: ''
  type: Support
  url: https://developer.cisco.com/site/support/
- group: company
  title: ''
  type: Blog
  url: https://blogs.cisco.com/tag/psirt
- group: start
  title: ''
  type: SignUp
  url: https://apiconsole.cisco.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/CiscoPSIRT/openVulnAPI/blob/master/LICENSE.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: other
  href: https://artifacts.apis.io/cisco-psirt/privacy/cisco-psirt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-psirt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cisco-psirt/compliance/cisco-psirt-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cisco-psirt-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-psirt/data-license/cisco-psirt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-psirt-data-license.yml
created: '2026-08-19'
description: The Cisco Product Security Incident Response Team (PSIRT) openVuln API is Cisco's machine-readable vulnerability disclosure service. It lets security teams query Cisco security advisories by CVE, advisory ID, severity, publication date, affected product or specific IOS/IOS-XE release, and returns CVRF and OVAL content alongside JSON. It is one of the few Cisco surfaces with a genuinely public, fetchable OpenAPI 3.0.3 document, published in the CiscoPSIRT GitHub organization.
finops:
- has_sources: true
  method: derived
  name: Cisco PSIRT openVuln API Finops
  primary_unit: ''
  service_category: ''
  slug: cisco-psirt-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco.png
json_schemas:
- name: AdvisoriesErrors
  property_count: 2
  slug: cisco-psirt-advisories-errors
- name: Advisories
  property_count: 17
  slug: cisco-psirt-advisories
- name: OSData
  property_count: 3
  slug: cisco-psirt-osdata
- name: PlatformData
  property_count: 3
  slug: cisco-psirt-platform-data
jsonld:
- class_count: 23
  name: Cisco Psirt Context
  property_count: 25
  slug: cisco-psirt-context
layout: provider
modified: '2026-08-19'
name: Cisco PSIRT openVuln API
nav: Providers
network: true
overview: 'Cisco PSIRT openVuln API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Current Endpoints API, Obsolete Endpoints API, and Sunset Endpoints API. Tagged areas include Security, Vulnerability Management, Threat Intelligence, Disclosure, and Compliance.


  The Cisco PSIRT openVuln API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cisco PSIRT openVuln API''s developer surface includes authentication, developer portal, documentation, API reference, CLI, getting-started guide, FAQ, and 44 more developer resources.'
plans:
- name: Cisco PSIRT openVuln API Plans Pricing
  plan_count: 0
  slug: cisco-psirt-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Cisco PSIRT openVuln API Rate Limits
  slug: cisco-psirt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Cisco PSIRT openVuln API API Rules
  rule_count: 68
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 9
  slug: cisco-psirt-rules
scopes:
- name: Cisco PSIRT openVuln API Scopes
  scope_count: 2
  slug: cisco-psirt-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 62.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.14
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 77.8
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cisco-psirt/cisco-psirt-2026-09-02T145044.png
security:
- kind: authentication
  name: Cisco PSIRT openVuln API Authentication
  slug: cisco-psirt-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Cisco PSIRT openVuln API Domain Security
  slug: cisco-psirt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cisco PSIRT openVuln API Vulnerability Disclosure
  slug: cisco-psirt-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco PSIRT openVuln API Trust Center
  slug: cisco-psirt-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, BSI C5, GDPR
skill_count: 4
skills:
- name: check-whether-a-cve-affects-cisco-products
  slug: cisco-psirt-check-cve-exposure
  url: https://artifacts.apis.io/cisco-psirt/skills/cisco-psirt-check-cve-exposure.md
- name: check-whether-a-specific-cisco-software-release-is-affected
  slug: cisco-psirt-check-software-release
  url: https://artifacts.apis.io/cisco-psirt/skills/cisco-psirt-check-software-release.md
- name: incrementally-sync-new-and-updated-cisco-advisories
  slug: cisco-psirt-monitor-new-advisories
  url: https://artifacts.apis.io/cisco-psirt/skills/cisco-psirt-monitor-new-advisories.md
- name: triage-cisco-advisories-by-severity
  slug: cisco-psirt-triage-critical-advisories
  url: https://artifacts.apis.io/cisco-psirt/skills/cisco-psirt-triage-critical-advisories.md
slug: cisco-psirt
tags:
- Security
- Vulnerability Management
- Threat Intelligence
- Disclosure
- Compliance
- Networking
website: https://www.cisco.com/
---
