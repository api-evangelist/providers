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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The TUF specification defines the structure of update repositories including the root, targets, snapshot, and timestamp metadata files. Each metadata file has a defined schema with signatures, expirat
  name: TUF Repository Specification
  slug: tuf-spec
- description: The official Python reference implementation of The Update Framework (TUF) specification. Provides a metadata API for reading and writing TUF metadata files, an ngclient API implementing the TUF clien
  name: TUF Python Reference Implementation
  slug: python-tuf
- description: A Go implementation of The Update Framework (TUF), heavily influenced by python-tuf's design. Provides metadata, TrustedMetadata, and Updater packages implementing the TUF client workflow and specific
  name: TUF Go Implementation
  slug: go-tuf
- description: A Rust implementation of The Update Framework (TUF) specification providing a strongly-typed API for working with TUF metadata, verifying signatures, and implementing the TUF client update workflow.
  name: TUF Rust Implementation
  slug: rust-tuf
- description: A JavaScript/TypeScript implementation of The Update Framework (TUF) for use in Node.js environments and browser-based update systems. Enables TUF-compliant software update verification in the JavaScr
  name: TUF JavaScript Implementation
  slug: tuf-js
- description: 'A TUF repository management and signing tool designed for use in CI/CD pipelines. Enables teams to maintain a TUF repository using GitHub Actions and other CI systems for automated, policy-driven key '
  name: TUF on CI
  slug: tuf-on-ci
- description: The official TUF client conformance test suite for verifying that TUF client implementations correctly implement the TUF specification, including proper handling of all attack vectors and edge cases.
  name: TUF Conformance Test Suite
  slug: tuf-conformance
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/tuf/plans/tuf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tuf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tuf/rate-limits/tuf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tuf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tuf/finops/tuf-finops.yml
  title: ''
  type: FinOps
  url: finops/tuf-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/theupdateframework/specification/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/theupdateframework/specification/releases
- group: auth
  href: https://artifacts.apis.io/tuf/security/tuf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theupdateframework.io/
- group: docs
  title: ''
  type: Documentation
  url: https://theupdateframework.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://theupdateframework.io/docs/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theupdateframework
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/theupdateframework/python-tuf
- group: docs
  title: ''
  type: Specification
  url: https://theupdateframework.github.io/specification/latest/
- group: company
  title: ''
  type: Blog
  url: https://theupdateframework.io/resources/news/
- group: other
  title: ''
  type: CNCF
  url: https://www.cncf.io/projects/the-update-framework-tuf/
- group: operate
  title: ''
  type: Community
  url: https://github.com/theupdateframework/community
- group: design
  href: https://artifacts.apis.io/tuf/json-ld/tuf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tuf-context.jsonld
- group: docs
  href: https://artifacts.apis.io/tuf/json-schema/tuf-root-metadata-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tuf-root-metadata-schema.json
- group: docs
  href: https://artifacts.apis.io/tuf/json-schema/tuf-targets-metadata-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tuf-targets-metadata-schema.json
- group: docs
  href: https://artifacts.apis.io/tuf/json-schema/tuf-snapshot-metadata-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tuf-snapshot-metadata-schema.json
- group: docs
  href: https://artifacts.apis.io/tuf/json-schema/tuf-timestamp-metadata-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/tuf-timestamp-metadata-schema.json
- group: design
  href: https://artifacts.apis.io/tuf/vocabulary/tuf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuf-vocabulary.yml
created: '2026-03-16'
description: TUF (The Update Framework) is a CNCF graduated framework for securing software update systems. It provides a specification for how software repositories should be structured and how clients should verify updates to protect against key compromise, rollback attacks, and mix-and-match attacks. TUF is used by many package managers and update systems including PyPI, Sigstore, and various Linux distributions. The framework defines a four-role metadata structure (root, targets, snapshot, timestamp) with threshold signing and delegation capabilities for scalable trust management.
examples:
- key_count: 4
  name: The Update Framework (TUF) Python Client Usage Example
  slug: tuf-python-client-usage-example
- key_count: 3
  name: The Update Framework (TUF) Root Metadata Example
  slug: tuf-root-metadata-example
- key_count: 3
  name: The Update Framework (TUF) Targets Metadata Example
  slug: tuf-targets-metadata-example
finops:
- has_sources: false
  method: generated
  name: The Update Framework (TUF) Finops
  primary_unit: request
  service_category: API
  slug: tuf-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tuf.png
json_schemas:
- name: TUF Root Metadata
  property_count: 2
  slug: tuf-root-metadata
- name: TUF Snapshot Metadata
  property_count: 2
  slug: tuf-snapshot-metadata
- name: TUF Targets Metadata
  property_count: 2
  slug: tuf-targets-metadata
- name: TUF Timestamp Metadata
  property_count: 2
  slug: tuf-timestamp-metadata
json_structures:
- name: The Update Framework (TUF) Root Metadata Structure
  property_count: 0
  slug: tuf-root-metadata-structure
- name: The Update Framework (TUF) Targets Metadata Structure
  property_count: 0
  slug: tuf-targets-metadata-structure
jsonld:
- class_count: 0
  name: Tuf Context
  property_count: 12
  slug: tuf-context
layout: provider
modified: '2026-05-03'
name: The Update Framework (TUF)
nav: Providers
network: true
overview: 'The Update Framework (TUF) is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CNCF, Cloud-Native, Graduated, Security, and Software Supply Chain.


  The The Update Framework (TUF) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Update Framework (TUF)''s developer surface includes documentation, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: The Update Framework (TUF) Plans Pricing
  plan_count: 3
  slug: tuf-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: The Update Framework (TUF) Rate Limits
  slug: tuf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: The Update Framework (TUF) — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: tuf-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 26.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 27.0
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 26.2
  previous_composite: 24.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tuf/tuf-2026-06-20T195821.png
security:
- kind: domain-security
  name: The Update Framework (TUF) Domain Security
  slug: tuf-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tuf
tags:
- CNCF
- Cloud-Native
- Graduated
- Security
- Software Supply Chain
- Software Updates
- Verification
website: https://theupdateframework.io/
---
