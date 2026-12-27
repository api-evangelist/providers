---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: quarter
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://pub.dev/api
  baseurl_source: declared
  description: Search for packages, retrieve package metadata, version details, publisher information, and scoring data from the official Dart and Flutter package registry.
  name: pub.dev Packages API
  slug: pub-dev-packages-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/pub-dev/capabilities/pub-dev-capability-edges.yml
  title: pub.dev Business Capability Map
  type: CapabilityMap
  url: capabilities/pub-dev-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/pub-dev/rules/pub-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pub-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pub-dev/json-ld/pub-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pub-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pub-dev/vocabulary/pub-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pub-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pub-dev/data-model/pub-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pub-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/pub-dev/cli/pub-dev-cli.yml
  title: ''
  type: CLI
  url: cli/pub-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/pub-dev/conventions/pub-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pub-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/pub-dev/lifecycle/pub-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pub-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pub-dev/conformance/pub-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pub-dev-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pub-dev/well-known/pub-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pub-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/pub-dev/well-known/pub-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pub-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/pub-dev/hosts/pub-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pub-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/pub-dev/integrations/pub-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pub-dev-integration-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://pub.dev/help
- group: commercial
  href: https://artifacts.apis.io/pub-dev/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: commercial
  href: https://artifacts.apis.io/pub-dev/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://pub.dev
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dart-lang/pub-dev/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/dart-lang/pub-dev/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/dart-lang/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dart-lang/pub-dev/blob/master/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/dart-lang/pub-dev/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/pub-dev/security/pub-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pub-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pub-dev/security/pub-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pub-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://pub.dev/help/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.google.com/intl/en/policies/privacy/
- group: auth
  title: ''
  type: Security
  url: https://pub.dev/security
- group: operate
  title: ''
  type: Contact
  url: mailto:support@pub.dev
- group: other
  title: ''
  type: Feed
  url: https://pub.dev/feed.atom
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dart-lang/pub-dev
- group: commercial
  href: https://artifacts.apis.io/pub-dev/data-license/pub-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pub-dev-data-license.yml
created: '2026-06-13'
description: The official package repository for Dart and Flutter apps, maintained by Google. Provides a REST API for searching packages, retrieving package metadata and version information, downloading package archives, and accessing publisher and scoring information.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://pub.dev/favicon.ico
json_schemas:
- name: GetApiPackageNameCompletionDataResponse
  property_count: 1
  slug: pub-dev-get-api-package-name-completion-data-response
- name: GetApiPackageNamesResponse
  property_count: 2
  slug: pub-dev-get-api-package-names-response
jsonld:
- class_count: 3
  name: Pub Dev Context
  property_count: 3
  slug: pub-dev-context
layout: provider
modified: '2026-09-16'
name: pub.dev
nav: Providers
network: true
overview: 'pub.dev is listed with 1 API on the [APIs.io](https://apis.io/) network: Packages API. Tagged areas include Dart, Flutter, Package Registry, Package Management, and Open Source.


  The pub.dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pub.dev''s developer surface includes CLI, support, documentation, and 29 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 11
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: pub.dev API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: pub-dev-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: base
      contribution: 3.6
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 29.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.5
  coverage:
    artifact_dirs: 27
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 65.0
  previous_composite: 34.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pub-dev/pub-dev-2026-06-20T192237.png
security:
- kind: domain-security
  name: pub.dev Domain Security
  slug: pub-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: pub.dev Vulnerability Disclosure
  slug: pub-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pub-dev
tags:
- Dart
- Flutter
- Package Registry
- Package Management
- Open Source
website: https://pub.dev
---
