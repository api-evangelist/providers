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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Subversion Agentic Access
  operation_count: 8
  slug: svn-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- description: The Subversion C library provides the low-level API for building tools and integrations. It includes the libsvn_client, libsvn_ra, libsvn_wc, and libsvn_repos libraries for client operations, reposito
  name: SVN C Library API
  slug: svn-c-api
- description: Python bindings for Subversion C libraries, providing access to client and repository operations via pysvn and the official svn.client Python module.
  name: SVN Python Bindings
  slug: svn-python-bindings
- description: SVNKit is a pure Java Subversion client library providing full access to Subversion repository and working copy data. Used by major IDE plugins including IntelliJ IDEA and Eclipse Subclipse.
  name: SVNKit Java Library
  slug: svn-java-bindings
- baseURL: https://svn.example.com/repos/
  baseurl_source: declared
  description: Commit lifecycle — create transaction, stage changes, finalize
  name: Subversion Commits API
  slug: svn-commits-api
- baseURL: https://svn.example.com/repos/
  baseurl_source: declared
  description: File and directory content retrieval
  name: Subversion Files API
  slug: svn-files-api
- baseURL: https://svn.example.com/repos/
  baseurl_source: declared
  description: Log, blame, and revision history operations
  name: Subversion History API
  slug: svn-history-api
- baseURL: https://svn.example.com/repos/
  baseurl_source: declared
  description: Repository root and metadata operations
  name: Subversion Repository API
  slug: svn-repository-api
artifact_total: 27
collections:
- collection_type: open
  name: SVN WebDAV HTTP Commits API
  slug: open-svn-commits-api
- collection_type: open
  name: SVN WebDAV HTTP Commits Files API
  slug: open-svn-files-api
- collection_type: open
  name: SVN WebDAV HTTP Commits History API
  slug: open-svn-history-api
- collection_type: open
  name: SVN WebDAV HTTP Commits Repository API
  slug: open-svn-repository-api
- collection_type: open
  name: SVN WebDAV HTTP API
  slug: open-svn-webdav
common:
- group: commercial
  href: https://artifacts.apis.io/svn/plans/svn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/svn-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/svn/rate-limits/svn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/svn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/svn/finops/svn-finops.yml
  title: ''
  type: FinOps
  url: finops/svn-finops.yml
- group: other
  href: https://artifacts.apis.io/svn/capabilities/svn-capability-edges.yml
  title: Subversion Business Capability Map
  type: CapabilityMap
  url: capabilities/svn-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/subversion/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: agent
  href: https://artifacts.apis.io/svn/agentic-access/svn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/svn-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/svn/security/svn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/svn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/svn/security/svn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/svn-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/svn/authentication/svn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/svn-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://subversion.apache.org/quick-start
- group: other
  title: ''
  type: Book
  url: https://svnbook.red-bean.com/
- group: other
  title: ''
  type: Downloads
  url: https://subversion.apache.org/download/
- group: auth
  title: ''
  type: Security
  url: https://subversion.apache.org/security/
- group: operate
  title: ''
  type: FAQ
  url: https://subversion.apache.org/faq.html
- group: operate
  title: ''
  type: Community
  url: https://subversion.apache.org/mailing-lists.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/apache/subversion
- group: commercial
  title: ''
  type: License
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: other
  title: ''
  type: Features
  url: https://subversion.apache.org/features.html
- group: build
  title: ''
  type: Package
  url: https://packages.apache.org/subversion
created: '2024-01-01'
description: Apache Subversion (SVN) is a centralized version control system that tracks changes to files and directories over time. It supports atomic commits, directory versioning, cheap branching and tagging, merge tracking, and binary file handling. SVN is served over HTTP/HTTPS using the WebDAV/DeltaV protocol via mod_dav_svn, or over a custom protocol using svnserve.
examples:
- key_count: 2
  name: Subversion Commit Example
  slug: svn-commit-example
- key_count: 3
  name: Subversion Get File Example
  slug: svn-get-file-example
finops:
- has_sources: false
  method: generated
  name: Subversion Finops
  primary_unit: request
  service_category: API
  slug: svn-finops
  template: true
image: https://subversion.apache.org/images/svn-square.jpg
json_schemas:
- name: SVN Commit
  property_count: 5
  slug: svn-commit
- name: SVN Repository
  property_count: 5
  slug: svn-repository
json_structures:
- name: Subversion Repository Structure
  property_count: 0
  slug: svn-repository-structure
jsonld:
- class_count: 0
  name: Svn Context
  property_count: 26
  slug: svn-context
layout: provider
modified: '2026-05-19'
name: Subversion
nav: Providers
network: true
overview: 'Subversion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Commits API, Files API, History API, and 4 more. Tagged areas include Apache, Open Source, Repository, Version Control, and Svn.


  The Subversion catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Subversion''s developer surface includes authentication, getting-started guide, FAQ, GitHub presence, and 17 more developer resources.'
plans:
- name: Subversion Plans Pricing
  plan_count: 3
  slug: svn-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Subversion Rate Limits
  slug: svn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Subversion — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: svn-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Subversion API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: svn-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: base
      contribution: -1.88
      facet: open_source
      score: 15.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.66
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.9
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 15.0
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/svn/svn-2026-06-20T194747.png
security:
- kind: authentication
  name: Subversion Authentication
  slug: svn-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Subversion Domain Security
  slug: svn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Subversion Vulnerability Disclosure
  slug: svn-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: svn
tags:
- Apache
- Open Source
- Repository
- Version Control
- Svn
- WebDAV
website: https://www.apache.org/
---
