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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The Notary Project specification defines the signature envelope format, trust store and trust policy for container image signing and verification. It supports multiple signature formats and integrates
  name: Notary Project Signing Specification
  slug: notary-spec
- description: Notation is the command-line tool that implements the Notary Project specifications for signing and verifying OCI artifacts stored in container registries. It supports signing with certificates stored
  name: Notation CLI
  slug: notation-cli
- description: notation-go is the official Go library for signing and verifying OCI artifacts using the Notary Project specifications. It provides the programmatic interface used by the Notation CLI and enables Go a
  name: notation-go Library
  slug: notation-go
- description: The Notation plugin extensibility specification defines the interface that third-party plugins must implement to integrate with Notation for key management, signing, and verification operations. Plugi
  name: Notation Plugin Extensibility
  slug: notation-plugin-framework
- description: Notary Project API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Notary Project API
  slug: notary-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/notary/rules/notary-rules.yml
  title: ''
  type: Spectral
  url: rules/notary-rules.yml
- group: design
  href: https://artifacts.apis.io/notary/rules/notary-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/notary-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/notary/vocabulary/notary-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notary-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/notary/conformance/notary-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notary-conformance.yml
- group: other
  href: https://artifacts.apis.io/notary/hosts/notary-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/notary-hosts.yml
- group: build
  href: https://artifacts.apis.io/notary/integrations/notary-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/notary-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/notary/vendors/notary-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/notary-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/notary/plans/notary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notary-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/notary/rate-limits/notary-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notary-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/notary/finops/notary-finops.yml
  title: ''
  type: FinOps
  url: finops/notary-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/notaryproject/specifications/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/notaryproject/specifications/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/notaryproject/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/notaryproject/.github/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/notaryproject/specifications/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/notary/security/notary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notary-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notaryproject.dev
- group: docs
  title: ''
  type: Documentation
  url: https://notaryproject.dev/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://notaryproject.dev/docs/user-guides/installation/
- group: company
  title: ''
  type: Blog
  url: https://notaryproject.dev/blog/
- group: operate
  title: ''
  type: FAQ
  url: https://notaryproject.dev/docs/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notaryproject
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/notaryproject/notation
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/notaryproject/notation/releases
- group: docs
  href: https://artifacts.apis.io/notary/json-schema/notary-trust-policy-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/notary-trust-policy-schema.json
- group: docs
  href: https://artifacts.apis.io/notary/json-schema/notary-plugin-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/notary-plugin-schema.json
- group: docs
  href: https://artifacts.apis.io/notary/json-schema/notary-plugin-protocol-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/notary-plugin-protocol-schema.json
- group: docs
  href: https://artifacts.apis.io/notary/json-schema/notary-signature-envelope-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/notary-signature-envelope-schema.json
- group: design
  href: https://artifacts.apis.io/notary/json-ld/notary-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notary-context.jsonld
coverage:
  checked: '2026-12-19'
  detail: Documentation is publicly available but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://notaryproject.dev/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-16'
description: The Notary Project is a CNCF incubating set of specifications and tools for signing and verifying container images and other OCI artifacts. It provides Notation, a CLI and library for signing artifacts stored in OCI-compliant registries. The project defines standards for signature formats, trust policies, and verification workflows to secure software supply chains.
finops:
- has_sources: false
  method: generated
  name: Notary Project Finops
  primary_unit: request
  service_category: API
  slug: notary-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/notary.png
json_schemas:
- name: Notary Project Plugin Protocol
  property_count: 0
  slug: notary-plugin-protocol
- name: Notation Plugin Protocol
  property_count: 0
  slug: notary-plugin
- name: Notary Project JWS Signature Envelope
  property_count: 4
  slug: notary-signature-envelope
- name: Notary Project Trust Policy
  property_count: 2
  slug: notary-trust-policy
jsonld:
- class_count: 7
  name: Notary Context
  property_count: 32
  slug: notary-context
layout: provider
modified: '2026-04-28'
name: Notary Project
nav: Providers
network: true
overview: 'Notary Project is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, Container Security, Image Signing, Incubating, and OCI.


  The Notary Project catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Notary Project''s developer surface includes documentation, getting-started guide, engineering blog, FAQ, changelog, and 24 more developer resources.'
plans:
- name: Notary Project Plans Pricing
  plan_count: 3
  slug: notary-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Notary Project Rate Limits
  slug: notary-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Notary Project — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: notary-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Notary Project API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: notary-rules
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 7.4
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 26.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.0
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.8
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 25.6
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 100.0
  previous_composite: 33.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
screenshot: https://apis.io/screenshots/notary/notary-2026-06-20T190421.png
security:
- kind: domain-security
  name: Notary Project Domain Security
  slug: notary-domain-security
  summary_line: TLSv1.3 · HSTS
slug: notary
tags:
- Cloud-Native
- Container Security
- Image Signing
- Incubating
- OCI
- Verification
website: https://notaryproject.dev
---
