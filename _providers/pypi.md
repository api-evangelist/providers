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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PyPI Agentic Access
  operation_count: 8
  slug: pypi-agentic-access
  summary_line: 8 operations
api_count: 3
apis:
- description: 'PyPI provides RSS feeds that allow developers and tools to monitor package activity on the Python Package Index. Three feeds are available: the Newest Packages feed for recently registered projects, t'
  name: PyPI RSS Feeds
  slug: feeds
- baseURL: https://pypistats.org/api
  baseurl_source: spec
  description: Retrieve aggregate download statistics and time series data for Python packages.
  name: PyPI Downloads API
  phrasing_intents:
  - id: getRecentDownloads
    intent: Get a package's recent downloads
    question: How many downloads did my package get in the last day, week and month?
  - id: getOverallDownloads
    intent: Get a package's overall download time series
    question: What is the daily download trend for my package over time?
  - id: getDownloadsByPythonMajor
    intent: Get a package's downloads by Python major version
    question: How many downloads does my package get on Python 2 versus Python 3?
  - id: getDownloadsByPythonMinor
    intent: Get a package's downloads by Python minor version
    question: How many downloads has a package had under each Python minor version?
  - id: getDownloadsBySystem
    intent: Get a package's downloads by operating system
    question: How many downloads does my package get on Windows versus Linux?
  phrasing_ops: 5
  slug: pypi-downloads-api
- baseURL: https://pypi.org
  baseurl_source: spec
  description: Retrieve metadata about Python packages hosted on PyPI, including release information, download URLs, and vulnerability data.
  name: PyPI Projects API
  phrasing_intents:
  - id: getProjectMetadata
    intent: Get a package's latest version metadata
    question: What are the latest release, download URLs and known vulnerabilities for a package?
  - id: getProjectVersionMetadata
    intent: Get a specific package version's metadata
    question: What download URLs and hashes does one specific version of a package have?
  phrasing_ops: 2
  slug: pypi-projects-api
- baseURL: https://pypi.org
  baseurl_source: spec
  description: Retrieve digital attestations and provenance information for Python package distribution files hosted on PyPI.
  name: PyPI Provenance API
  phrasing_intents:
  - id: getFileProvenance
    intent: Get provenance for a package file
    question: How do I verify the attestation for a specific wheel or source distribution file?
  phrasing_ops: 1
  slug: pypi-provenance-api
artifact_total: 28
collections:
- collection_type: open
  name: PyPI Index Downloads API
  slug: open-pypi-downloads-api
- collection_type: open
  name: PyPI Downloads Index API
  slug: open-pypi-index-api
- collection_type: open
  name: PyPI Integrity API
  slug: open-pypi-integrity-api
- collection_type: open
  name: PyPI JSON API
  slug: open-pypi-json-api
- collection_type: open
  name: PyPI Index Downloads Projects API
  slug: open-pypi-projects-api
- collection_type: open
  name: PyPI Index Downloads Provenance API
  slug: open-pypi-provenance-api
- collection_type: open
  name: PyPI Stats API
  slug: open-pypi-stats-api
- collection_type: open
  name: PyPI Index Downloads Upload API
  slug: open-pypi-upload-api
common:
- group: design
  href: https://artifacts.apis.io/pypi/rules/pypi-rules.yml
  title: ''
  type: Spectral
  url: rules/pypi-rules.yml
- group: design
  href: https://artifacts.apis.io/pypi/rules/pypi-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/pypi-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/pypi/json-ld/pypi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pypi-context.jsonld
- group: design
  href: https://artifacts.apis.io/pypi/vocabulary/pypi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pypi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pypi/data-model/pypi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pypi-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://pypi.org/security/
- group: design
  href: https://artifacts.apis.io/pypi/errors/pypi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pypi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pypi/conformance/pypi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pypi-conformance.yml
- group: other
  href: https://artifacts.apis.io/pypi/overlays/pypi-downloads-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pypi-downloads-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/pypi/hosts/pypi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pypi-hosts.yml
- group: build
  href: https://artifacts.apis.io/pypi/integrations/pypi-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pypi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pypi/vendors/pypi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pypi-vendors.yml
- group: build
  href: https://artifacts.apis.io/pypi/packages/pypi-packages.yml
  title: ''
  type: SDKs
  url: packages/pypi-packages.yml
- group: build
  href: https://artifacts.apis.io/pypi/packages/pypi-packages.yml
  title: ''
  type: Packages
  url: packages/pypi-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.python.org/3/using/index.html
- group: commercial
  href: https://artifacts.apis.io/pypi/plans/pypi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pypi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pypi/rate-limits/pypi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pypi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pypi/finops/pypi-finops.yml
  title: ''
  type: FinOps
  url: finops/pypi-finops.yml
- group: agent
  href: https://artifacts.apis.io/pypi/agentic-access/pypi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pypi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pypi/security/pypi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pypi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pypi/security/pypi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pypi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pypi/authentication/pypi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pypi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pypi
- group: start
  title: ''
  type: Portal
  url: https://docs.pypi.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pypi.org/api/
- group: company
  title: ''
  type: Website
  url: https://pypi.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.python.org/pypi.org/Terms-of-Use/
- group: operate
  title: ''
  type: Support
  url: https://pypi.org/help/
- group: company
  title: ''
  type: Blog
  url: https://blog.pypi.org/
- group: start
  title: ''
  type: Login
  url: https://pypi.org/account/login/
- group: commercial
  href: https://artifacts.apis.io/pypi/terms/pypi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pypi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pypi/eligibility/pypi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pypi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pypi/data-license/pypi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pypi-data-license.yml
created: '2025-03-01'
description: PyPI (Python Package Index) is the official repository of software for the Python programming language, offering a central hub where developers can publish, discover, and distribute Python packages. The platform provides a rich set of public APIs that enable querying package metadata, retrieving download statistics, accessing release files, and integrating supply‑chain provenance data. These APIs support automation, analytics, and tooling across the entire Python ecosystem, helping both open‑source maintainers and enterprise users manage their package workflows.
finops:
- has_sources: true
  method: generated
  name: PyPI Finops
  primary_unit: ''
  service_category: Package Registry
  slug: pypi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pypi.png
json_schemas:
- name: DownloadTimeSeries
  property_count: 3
  slug: pypi-download-time-series
- name: PyPI Project Metadata
  property_count: 24
  slug: pypi-project-metadata
- name: ProjectResponse
  property_count: 5
  slug: pypi-project-response
- name: PyPI Provenance
  property_count: 2
  slug: pypi-provenance
- name: RecentDownloads
  property_count: 3
  slug: pypi-recent-downloads
- name: VersionResponse
  property_count: 4
  slug: pypi-version-response
jsonld:
- class_count: 0
  name: Pypi Context
  property_count: 5
  slug: pypi-context
layout: provider
modified: '2026-05-19'
name: PyPI
nav: Providers
network: true
overview: 'PyPI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Downloads API, Projects API, Provenance API, and 1 more. Tagged areas include Developer Tools, Open Source, Package Management, Packages, and Python.


  The PyPI catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  PyPI''s developer surface includes getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 27 more developer resources.'
plans:
- name: PyPI Plans Pricing
  plan_count: 1
  slug: pypi-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: PyPI Rate Limits
  slug: pypi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: PyPI — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: pypi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PyPI API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: pypi-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 45.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.8
  coverage:
    artifact_dirs: 32
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.8
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 55.8
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pypi/pypi-2026-06-20T192329.png
security:
- kind: authentication
  name: PyPI Authentication
  slug: pypi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PyPI Domain Security
  slug: pypi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PyPI Vulnerability Disclosure
  slug: pypi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pypi
tags:
- Developer Tools
- Open Source
- Package Management
- Packages
- Python
website: https://pypi.org/
---
