---
access_model:
  confidence: high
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
  - scopes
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
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Red Hat Enterprise Linux Agentic Access
  operation_count: 8
  slug: rhel-agentic-access
  summary_line: 8 operations
api_count: 2
apis:
- baseURL: https://access.redhat.com/hydra/rest/securitydata
  baseurl_source: contract
  description: Red Hat Security Advisories (CSAF/CVRF)
  name: Red Hat Enterprise Linux Advisories API
  slug: rhel-advisories-api
- baseURL: https://access.redhat.com/hydra/rest/securitydata
  baseurl_source: contract
  description: Open Vulnerability and Assessment Language data
  name: Red Hat Enterprise Linux OVAL API
  slug: rhel-oval-api
- baseURL: https://api.access.redhat.com/management/v1
  baseurl_source: declared
  description: Subscription and entitlement management
  name: Red Hat Enterprise Linux Subscriptions API
  slug: rhel-subscriptions-api
- baseURL: https://api.access.redhat.com/management/v1
  baseurl_source: declared
  description: Registered system management
  name: Red Hat Enterprise Linux Systems API
  slug: rhel-systems-api
- baseURL: https://access.redhat.com/hydra/rest/securitydata
  baseurl_source: contract
  conformant_ops: 0
  description: Common Vulnerabilities and Exposures data
  name: Red Hat Enterprise Linux CV Es API
  slug: rhel-cves-api
artifact_total: 36
collections:
- collection_type: open
  name: Red Hat Security Data Advisories API
  slug: open-rhel-advisories-api
- collection_type: open
  name: Red Hat Security Data Advisories CVEs API
  slug: open-rhel-cves-api
- collection_type: open
  name: Red Hat Security Data Advisories OVAL API
  slug: open-rhel-oval-api
- collection_type: open
  name: Red Hat Security Data API
  slug: open-rhel-security-data
- collection_type: open
  name: Red Hat Subscription Management API
  slug: open-rhel-subscription-management
- collection_type: open
  name: Red Hat Security Data Advisories Subscriptions API
  slug: open-rhel-subscriptions-api
- collection_type: open
  name: Red Hat Security Data Advisories Systems API
  slug: open-rhel-systems-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/red-hat-enterprise-linux/overview
- group: commercial
  href: https://artifacts.apis.io/rhel/plans/rhel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rhel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rhel/rate-limits/rhel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rhel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rhel/finops/rhel-finops.yml
  title: ''
  type: FinOps
  url: finops/rhel-finops.yml
- group: other
  href: https://artifacts.apis.io/rhel/capabilities/rhel-capability-edges.yml
  title: Red Hat Enterprise Linux Business Capability Map
  type: CapabilityMap
  url: capabilities/rhel-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/RedHatOfficial/rhsecapi/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/RedHatOfficial/rhsecapi/releases
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/RedHatOfficial/rhsecapi/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/rhel/agentic-access/rhel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rhel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rhel/security/rhel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rhel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rhel/security/rhel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rhel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rhel/security/rhel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rhel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rhel/authentication/rhel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rhel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rhel/scopes/rhel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rhel-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.redhat.com/en/rss/blog
- group: start
  title: ''
  type: Portal
  url: https://access.redhat.com
- group: other
  title: ''
  type: Developer
  url: https://developers.redhat.com/products/rhel
- group: docs
  title: ''
  type: Documentation
  url: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/
- group: start
  title: ''
  type: HybridCloudConsole
  url: https://console.redhat.com
- group: other
  title: ''
  type: APIManagement
  url: https://access.redhat.com/management/api
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/RedHatOfficial
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/redhat-cop
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com
- group: auth
  title: ''
  type: Authentication
  url: https://access.redhat.com/articles/3626371
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/rhel/refs/heads/main/rules/rhel-rules.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rhel/refs/heads/main/json-schema/rhel-cve-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rhel/refs/heads/main/json-schema/rhel-system-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rhel/refs/heads/main/json-ld/rhel-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rhel/refs/heads/main/vocabulary/rhel-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/rhel/terms/rhel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rhel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rhel/privacy/rhel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rhel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rhel/compliance/rhel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rhel-compliance.yml
- group: other
  href: https://artifacts.apis.io/rhel/eligibility/rhel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rhel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rhel/ai-preferences/rhel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rhel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rhel/data-license/rhel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rhel-data-license.yml
created: '2024-01-01'
description: Red Hat Enterprise Linux (RHEL) is the world's leading enterprise Linux platform, providing APIs and services for subscription management, security insights, compliance monitoring, vulnerability assessment, patch management, content delivery, and automation. The Red Hat Hybrid Cloud Console exposes a comprehensive suite of REST APIs for managing RHEL systems at scale.
examples:
- key_count: 2
  name: Red Hat Enterprise Linux Get Cve Example
  slug: rhel-get-cve-example
- key_count: 2
  name: Red Hat Enterprise Linux List Cves Example
  slug: rhel-list-cves-example
finops:
- has_sources: true
  method: generated
  name: Red Hat Enterprise Linux Finops
  primary_unit: ''
  service_category: Operating System Subscription
  slug: rhel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rhel.png
json_schemas:
- name: Advisory
  property_count: 5
  slug: rhel-advisory
- name: Allocation
  property_count: 6
  slug: rhel-allocation
- name: RHEL CVE
  property_count: 11
  slug: rhel-cve
- name: CVEDetail
  property_count: 11
  slug: rhel-cvedetail
- name: CVESummary
  property_count: 11
  slug: rhel-cvesummary
- name: Pagination
  property_count: 3
  slug: rhel-pagination
- name: Subscription
  property_count: 7
  slug: rhel-subscription
- name: RHEL System
  property_count: 10
  slug: rhel-system
json_structures:
- name: Red Hat Enterprise Linux Cve Structure
  property_count: 0
  slug: rhel-cve-structure
- name: Red Hat Enterprise Linux Structure
  property_count: 0
  slug: rhel-structure
jsonld:
- class_count: 33
  name: Rhel Context
  property_count: 0
  slug: rhel-context
layout: provider
modified: '2026-05-19'
name: Red Hat Enterprise Linux
nav: Providers
network: true
overview: 'Red Hat Enterprise Linux publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Advisories API, OVAL API, Subscriptions API, and 2 more. Tagged areas include Automation, Compliance, Enterprise, Linux, and Operating System.


  The Red Hat Enterprise Linux catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Red Hat Enterprise Linux''s developer surface includes authentication, engineering blog, developer portal, documentation, support, and 33 more developer resources.'
plans:
- name: Red Hat Enterprise Linux Plans Pricing
  plan_count: 7
  slug: rhel-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Red Hat Enterprise Linux Rate Limits
  slug: rhel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Red Hat Enterprise Linux — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 2
  slug: rhel-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 9
  extends: []
  name: Red Hat Enterprise Linux API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 5
  slug: rhel-rules
scopes:
- name: Red Hat Enterprise Linux Scopes
  scope_count: 1
  slug: rhel-scopes
  summary_line: 1 scope · password
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: base
      contribution: -1.93
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 44.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.19
  coverage:
    artifact_dirs: 30
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 9.8
    contract_quality: 56.2
    developer_ergonomics: 38.4
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  open_source:
    applies: true
    score: 25.0
  previous_composite: 47.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/rhel/rhel-2026-06-20T193105.png
security:
- kind: authentication
  name: Red Hat Enterprise Linux Authentication
  slug: rhel-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Red Hat Enterprise Linux Domain Security
  slug: rhel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat Enterprise Linux Vulnerability Disclosure
  slug: rhel-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Red Hat Enterprise Linux Trust Center
  slug: rhel-trust-center
  summary_line: ISO 27001, ISO 27018, HIPAA
slug: rhel
tags:
- Automation
- Compliance
- Enterprise
- Linux
- Operating System
- Red Hat
- RHEL
- Security
- Subscription Management
- Vulnerability Management
website: https://www.redhat.com
---
