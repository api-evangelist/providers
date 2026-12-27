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
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: AboutCode Agentic Access
  operation_count: 21
  slug: aboutcode-agentic-access
  summary_line: 21 operations · 5 acting
api_count: 4
apis:
- baseURL: https://public.vulnerablecode.io
  baseurl_source: declared
  description: The Advisories API from AboutCode — 1 operation(s) for advisories.
  name: AboutCode Advisories API
  slug: aboutcode-advisories-api
- baseURL: https://public.vulnerablecode.io
  baseurl_source: declared
  description: The Affected By Advisories API from AboutCode — 1 operation(s) for affected by advisories.
  name: AboutCode Affected By Advisories API
  slug: aboutcode-affected-by-advisories-api
- baseURL: https://public.vulnerablecode.io
  baseurl_source: declared
  description: The Fixing Advisories API from AboutCode — 1 operation(s) for fixing advisories.
  name: AboutCode Fixing Advisories API
  slug: aboutcode-fixing-advisories-api
- baseURL: https://public.purldb.io
  baseurl_source: declared
  description: The from_purl API from AboutCode — 1 operation(s) for from_purl.
  name: AboutCode From Purl API
  slug: aboutcode-from-purl-api
- baseURL: https://public.vulnerablecode.io
  baseurl_source: declared
  description: The Package Types API from AboutCode — 1 operation(s) for package types.
  name: AboutCode Package Types API
  slug: aboutcode-package-types-api
- baseURL: https://public.purldb.io
  baseurl_source: declared
  description: The resources API from AboutCode — 3 operation(s) for resources.
  name: AboutCode Resources API
  slug: aboutcode-resources-api
- baseURL: https://public.purldb.io
  baseurl_source: declared
  description: The to_purl API from AboutCode — 1 operation(s) for to_purl.
  name: AboutCode To Purl API
  slug: aboutcode-to-purl-api
- baseURL: https://public.purldb.io
  baseurl_source: declared
  description: The users API from AboutCode — 1 operation(s) for users.
  name: AboutCode Users API
  slug: aboutcode-users-api
- baseURL: https://public.purldb.io
  baseurl_source: declared
  description: The validate API from AboutCode — 1 operation(s) for validate.
  name: AboutCode Validate API
  slug: aboutcode-validate-api
- baseURL: https://public.purldb.io
  baseurl_source: declared
  description: The Packages API from AboutCode — 10 operation(s) for packages.
  name: AboutCode Packages API
  slug: aboutcode-packages-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/aboutcode/capabilities/aboutcode-capability-edges.yml
  title: AboutCode Business Capability Map
  type: CapabilityMap
  url: capabilities/aboutcode-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aboutcode/agentic-access/aboutcode-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aboutcode-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aboutcode/rules/aboutcode-rules.yml
  title: ''
  type: Spectral
  url: rules/aboutcode-rules.yml
- group: design
  href: https://artifacts.apis.io/aboutcode/json-ld/aboutcode-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aboutcode-context.jsonld
- group: design
  href: https://artifacts.apis.io/aboutcode/vocabulary/aboutcode-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aboutcode-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aboutcode/data-model/aboutcode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aboutcode-data-model.yml
- group: design
  href: https://artifacts.apis.io/aboutcode/conformance/aboutcode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aboutcode-conformance.yml
- group: other
  href: https://artifacts.apis.io/aboutcode/hosts/aboutcode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aboutcode-hosts.yml
- group: other
  href: https://artifacts.apis.io/aboutcode/vendors/aboutcode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aboutcode-vendors.yml
- group: build
  href: https://artifacts.apis.io/aboutcode/packages/aboutcode-packages.yml
  title: ''
  type: SDKs
  url: packages/aboutcode-packages.yml
- group: build
  href: https://artifacts.apis.io/aboutcode/packages/aboutcode-packages.yml
  title: ''
  type: Packages
  url: packages/aboutcode-packages.yml
- group: auth
  href: https://artifacts.apis.io/aboutcode/authentication/aboutcode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aboutcode-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aboutcode/security/aboutcode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aboutcode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aboutcode.org/
- group: docs
  title: ''
  type: Documentation
  url: https://aboutcode.readthedocs.io
- group: start
  title: ''
  type: GettingStarted
  url: https://aboutcode.org/docs/getting_started/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://aboutcode.org/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://aboutcode.org/docs/about/releases/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aboutcode-org
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aboutcode.org/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aboutcode.org/terms/
created: '2026-11-24'
description: 'AboutCode is an open source community (sponsored by nexB) building free and open source tools and data for software composition analysis: ScanCode Toolkit and ScanCode.io for license and origin scanning, VulnerableCode for an open vulnerability database, PurlDB for package metadata keyed by Package URL (purl), DejaCode for compliance, and the ScanCode LicenseDB. It runs public instances of VulnerableCode and PurlDB with documented REST APIs.'
json_schemas:
- name: AdvisoryQuery
  property_count: 1
  slug: aboutcode-advisory-query
- name: GoLangPurlResponse
  property_count: 1
  slug: aboutcode-go-lang-purl-response
- name: PackageAPI
  property_count: 48
  slug: aboutcode-package-api
- name: PackageQuery
  property_count: 5
  slug: aboutcode-package-query
- name: PaginatedAdvisoryV3List
  property_count: 4
  slug: aboutcode-paginated-advisory-v3-list
- name: PaginatedAffectedByAdvisoryV3List
  property_count: 4
  slug: aboutcode-paginated-affected-by-advisory-v3-list
- name: PaginatedPackageAPIList
  property_count: 4
  slug: aboutcode-paginated-package-apilist
- name: PaginatedPackageV3List
  property_count: 4
  slug: aboutcode-paginated-package-v3-list
- name: PaginatedResourceAPIList
  property_count: 4
  slug: aboutcode-paginated-resource-apilist
- name: PurlValidateResponse
  property_count: 4
  slug: aboutcode-purl-validate-response
- name: ResourceAPI
  property_count: 32
  slug: aboutcode-resource-api
jsonld:
- class_count: 26
  name: Aboutcode Context
  property_count: 120
  slug: aboutcode-context
layout: provider
modified: '2026-11-24'
name: AboutCode
nav: Providers
network: true
overview: 'AboutCode publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Advisories API, Affected By Advisories API, Fixing Advisories API, and 7 more. Tagged areas include Open Source, Software Composition Analysis, Vulnerabilities, Licenses, and Package URL.


  The AboutCode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AboutCode''s developer surface includes authentication, documentation, getting-started guide, engineering blog, changelog, and 16 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 0
  name: AboutCode Rate Limits
  slug: aboutcode-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: AboutCode API Rules
  rule_count: 53
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 6
  slug: aboutcode-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 48.8
    discoverability: 67.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 60.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aboutcode/aboutcode-2026-12-08T090827.png
security:
- kind: authentication
  name: AboutCode Authentication
  slug: aboutcode-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AboutCode Domain Security
  slug: aboutcode-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aboutcode
tags:
- Open Source
- Software Composition Analysis
- Vulnerabilities
- Licenses
- Package URL
- SBOM
- Security
website: https://aboutcode.org/
---
