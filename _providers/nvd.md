---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    auth_clarity: bearer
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NVD Agentic Access
  operation_count: 5
  slug: nvd-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: The National Vulnerability Database (NVD) provides REST and RSS/Atom APIs for CVE (Common Vulnerabilities and Exposures) data. APIs deliver vulnerability descriptions, CVSS severity scores, affected p
  name: National Vulnerability Database API
  slug: nvd-overview
- baseURL: https://services.nvd.nist.gov/rest/json
  baseurl_source: spec
  conformant_ops: 1
  description: Common Platform Enumeration product dictionary
  name: NVD CPE API
  phrasing_intents:
  - id: getCPEs
    intent: Search the CPE dictionary
    question: Which CPE entries match a software name like Apache Tomcat?
  phrasing_ops: 1
  slug: nvd-cpe-api
- baseURL: https://services.nvd.nist.gov/rest/json
  baseurl_source: spec
  conformant_ops: 1
  description: CVE-to-product match criteria
  name: NVD CPE Match API
  phrasing_intents:
  - id: getCPEMatch
    intent: Get CPE match strings for a CVE
    question: Which CPE match strings are associated with a given CVE?
  phrasing_ops: 1
  slug: nvd-cpe-match-api
- baseURL: https://services.nvd.nist.gov/rest/json
  baseurl_source: spec
  description: Common Vulnerabilities and Exposures records
  name: NVD CVE API
  phrasing_intents:
  - id: getCVEs
    intent: Search CVE records
    question: How do I find CVEs that affect a specific CPE?
  phrasing_ops: 1
  slug: nvd-cve-api
- baseURL: https://services.nvd.nist.gov/rest/json
  baseurl_source: spec
  description: CVE record modification tracking
  name: NVD CVE Change History API
  phrasing_intents:
  - id: getCVEChangeHistory
    intent: Track changes to CVE records
    question: How has a CVE record changed over time?
  phrasing_ops: 1
  slug: nvd-cve-change-history-api
- baseURL: https://services.nvd.nist.gov/rest/json
  baseurl_source: spec
  conformant_ops: 1
  description: NVD data source organizations
  name: NVD Sources API
  phrasing_intents:
  - id: getSources
    intent: List data sources that feed the NVD
    question: Which organizations contribute vulnerability data to the National Vulnerability Database?
  phrasing_ops: 1
  slug: nvd-sources-api
artifact_total: 33
collections:
- collection_type: open
  name: NVD CVE CPE API
  slug: open-nvd-cpe-api
- collection_type: open
  name: NVD CVE CPE CPE Match API
  slug: open-nvd-cpe-match-api
- collection_type: open
  name: NVD CPE CVE API
  slug: open-nvd-cve-api
- collection_type: open
  name: NVD CVE CPE CVE Change History API
  slug: open-nvd-cve-change-history-api
- collection_type: open
  name: NVD CVE API
  slug: open-nvd-cve
- collection_type: open
  name: NVD CVE CPE Sources API
  slug: open-nvd-sources-api
common:
- group: operate
  href: https://artifacts.apis.io/nvd/rate-limits/nvd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nvd-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nvd/rules/nvd-rules.yml
  title: ''
  type: Spectral
  url: rules/nvd-rules.yml
- group: design
  href: https://artifacts.apis.io/nvd/rules/nvd-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/nvd-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/nvd/json-ld/nvd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nvd-context.jsonld
- group: design
  href: https://artifacts.apis.io/nvd/vocabulary/nvd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nvd-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nvd/data-model/nvd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nvd-data-model.yml
- group: design
  href: https://artifacts.apis.io/nvd/errors/nvd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nvd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nvd/conformance/nvd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nvd-conformance.yml
- group: other
  href: https://artifacts.apis.io/nvd/overlays/nvd-cpe-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nvd-cpe-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nvd/hosts/nvd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nvd-hosts.yml
- group: other
  href: https://artifacts.apis.io/nvd/vendors/nvd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nvd-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/nvd/plans/nvd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nvd-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/nvd/finops/nvd-finops.yml
  title: ''
  type: FinOps
  url: finops/nvd-finops.yml
- group: other
  href: https://artifacts.apis.io/nvd/capabilities/nvd-capability-edges.yml
  title: NVD Business Capability Map
  type: CapabilityMap
  url: capabilities/nvd-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nvd/agentic-access/nvd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nvd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nvd/security/nvd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nvd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nvd/authentication/nvd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nvd-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://nvd.nist.gov/developers
- group: company
  title: ''
  type: Website
  url: https://nvd.nist.gov/
- group: start
  title: ''
  type: GettingStarted
  url: https://nvd.nist.gov/developers/start-here
- group: auth
  title: ''
  type: Authentication
  url: https://nvd.nist.gov/developers/request-an-api-key
- group: operate
  title: ''
  type: RateLimits
  url: https://nvd.nist.gov/developers/start-here
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nvd.nist.gov/developers/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/nvd/terms/nvd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nvd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nvd/eligibility/nvd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nvd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nvd/data-license/nvd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nvd-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: Developer pages render only JavaScript shells, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://nvd.nist.gov/
  reason: js-rendered-docs
  state: unreadable
description: The National Vulnerability Database (NVD) provides REST APIs for CVE (Common Vulnerabilities and Exposures) data, CPE (Common Platform Enumeration) records, match criteria, and source organizations. APIs deliver vulnerability descriptions, CVSS severity scores, affected product lists, CWE classifications, and reference links for security monitoring and dependency alerting.
finops:
- has_sources: true
  method: generated
  name: NVD Finops
  primary_unit: request
  service_category: Public Sector / Security Data
  slug: nvd-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nvd.png
json_schemas:
- name: CPE
  property_count: 7
  slug: nvd-cpe
- name: CPEMatchResponse
  property_count: 5
  slug: nvd-cpematchresponse
- name: CPEResponse
  property_count: 7
  slug: nvd-cperesponse
- name: NVD CVE Record
  property_count: 14
  slug: nvd-cve
- name: CVEConfiguration
  property_count: 1
  slug: nvd-cveconfiguration
- name: CVEHistoryResponse
  property_count: 7
  slug: nvd-cvehistoryresponse
- name: CVEResponse
  property_count: 7
  slug: nvd-cveresponse
- name: CVSSMetricV2
  property_count: 4
  slug: nvd-cvssmetricv2
- name: CVSSMetricV3
  property_count: 5
  slug: nvd-cvssmetricv3
- name: ErrorResponse
  property_count: 1
  slug: nvd-errorresponse
- name: SourceResponse
  property_count: 5
  slug: nvd-sourceresponse
json_structures:
- name: NVD Structure
  property_count: 0
  slug: nvd-structure
jsonld:
- class_count: 8
  name: Nvd Context
  property_count: 14
  slug: nvd-context
layout: provider
modified: '2026-05-19'
name: NVD
nav: Providers
network: true
overview: 'NVD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including CPE API, CPE Match API, CVE API, and 3 more. Tagged areas include Security, CVE, CPE, Vulnerabilities, and CVSS.


  The NVD catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  NVD''s developer surface includes authentication, developer portal, getting-started guide, and 23 more developer resources.'
plans:
- name: NVD Plans Pricing
  plan_count: 2
  slug: nvd-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: NVD Rate Limits
  slug: nvd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NVD — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nvd-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: NVD API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: nvd-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 32.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.83
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.4
    catalog_earned_first_party: 0.0
    catalog_gap: 50.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 19.1
    contract_governance: 31.8
    contract_quality: 68.4
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nvd/nvd-2026-06-20T190537.png
security:
- kind: authentication
  name: NVD Authentication
  slug: nvd-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NVD Domain Security
  slug: nvd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nvd
tags:
- Security
- CVE
- CPE
- Vulnerabilities
- CVSS
- Vulnerability Management
website: https://nvd.nist.gov/
---
