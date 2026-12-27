---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Debian Agentic Access
  operation_count: 6
  slug: debian-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- baseURL: https://sources.debian.org/api
  baseurl_source: declared
  description: The Bugs API from Debian — 4 operation(s) for bugs.
  name: Debian Bugs API
  slug: debian-bugs-api
- baseURL: https://sources.debian.org/api
  baseurl_source: declared
  description: The Maintainers API from Debian — 1 operation(s) for maintainers.
  name: Debian Maintainers API
  slug: debian-maintainers-api
- baseURL: https://sources.debian.org/api
  baseurl_source: declared
  description: The Reproducibility API from Debian — 1 operation(s) for reproducibility.
  name: Debian Reproducibility API
  slug: debian-reproducibility-api
artifact_total: 22
collections:
- collection_type: open
  name: Debian Bug Tracking System API
  slug: open-debian-bts-api
- collection_type: open
  name: Debian Bug Tracking System Bugs API
  slug: open-debian-bugs-api
- collection_type: open
  name: Debian Bug Tracking System Bugs Copyright API
  slug: open-debian-copyright-api
- collection_type: open
  name: Debian Bug Tracking System Bugs Maintainers API
  slug: open-debian-maintainers-api
- collection_type: open
  name: Debian Bug Tracking System Bugs Patches API
  slug: open-debian-patches-api
- collection_type: open
  name: Debian Bug Tracking System Bugs Reproducibility API
  slug: open-debian-reproducibility-api
- collection_type: open
  name: Debian Bug Tracking System Bugs Sources API
  slug: open-debian-sources-api
- collection_type: open
  name: Debian Ultimate Database (UDD) Web Tools
  slug: open-debian-udd-api
common:
- group: commercial
  href: https://artifacts.apis.io/debian/plans/debian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/debian-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/debian/rate-limits/debian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/debian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/debian/finops/debian-finops.yml
  title: ''
  type: FinOps
  url: finops/debian-finops.yml
- group: other
  href: https://artifacts.apis.io/debian/capabilities/debian-capability-edges.yml
  title: Debian Business Capability Map
  type: CapabilityMap
  url: capabilities/debian-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/debian/agentic-access/debian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/debian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/debian/security/debian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/debian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/debian/security/debian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/debian-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://bits.debian.org/feeds/atom.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Debian
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/debian
- group: company
  title: ''
  type: Website
  url: https://www.debian.org/
- group: other
  title: ''
  type: Wiki
  url: https://wiki.debian.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.debian.org/doc/
- group: build
  title: ''
  type: GitLab
  url: https://salsa.debian.org/
- group: other
  title: ''
  type: Mailing Lists
  url: https://lists.debian.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.debian.org/legal/privacy
- group: commercial
  title: ''
  type: License
  url: https://www.debian.org/social_contract
- group: design
  href: https://artifacts.apis.io/debian/json-ld/debian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/debian-context.jsonld
- group: design
  href: https://artifacts.apis.io/debian/vocabulary/debian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/debian-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.debian.org/partners/
- group: commercial
  href: https://artifacts.apis.io/debian/terms/debian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/debian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/debian/privacy/debian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/debian-privacy-policy.yml
created: '2025-01-01'
description: Debian is a free operating system distribution maintained by the Debian Project, a community of more than a thousand volunteers worldwide. Debian provides a number of developer-facing services including a source-code browsing API at sources.debian.org, the Bug Tracking System (BTS) at bugs.debian.org, and the Ultimate Debian Database (UDD) - a single Postgres database aggregating package, bug, Lintian, popcon, and reproducibility data for cross-cutting queries.
finops:
- has_sources: false
  method: generated
  name: Debian Finops
  primary_unit: request
  service_category: API
  slug: debian-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/debian.png
json_schemas:
- name: Debian Bug Report
  property_count: 11
  slug: debian-bug
- name: Debian Source Package
  property_count: 10
  slug: debian-package
jsonld:
- class_count: 3
  name: Debian Context
  property_count: 12
  slug: debian-context
layout: provider
modified: '2026-05-19'
name: Debian
nav: Providers
network: true
overview: 'Debian publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bugs API, Maintainers API, and Reproducibility API. Tagged areas include Bug Tracker, Debian, Linux, Open Source, and Operating System.


  The Debian catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Debian''s developer surface includes engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Debian Plans Pricing
  plan_count: 3
  slug: debian-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Debian Rate Limits
  slug: debian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Debian — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: debian-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Debian — sources api rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 5
  slug: debian-sources-api-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 33.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 27.3
    contract_quality: 53.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/debian/debian-2026-06-20T175746.png
security:
- kind: domain-security
  name: Debian Domain Security
  slug: debian-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Debian Vulnerability Disclosure
  slug: debian-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: debian
tags:
- Bug Tracker
- Debian
- Linux
- Open Source
- Operating System
- Package Management
- Source Code
website: https://www.debian.org/
---
