---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.runonproof.com
  baseurl_source: declared
  description: 'RunOnProof API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: RunOnProof API
  slug: runonproof-com-api
artifact_total: 5
common:
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runonproof.com/docs/reference/api
- group: design
  href: https://artifacts.apis.io/runonproof-com/rules/runonproof-com-rules.yml
  title: ''
  type: Spectral
  url: rules/runonproof-com-rules.yml
- group: design
  href: https://artifacts.apis.io/runonproof-com/json-ld/runonproof-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runonproof-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/runonproof-com/vocabulary/runonproof-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runonproof-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runonproof-com/data-model/runonproof-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runonproof-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/runonproof-com/changelog/runonproof-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/runonproof-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/runonproof-com/conventions/runonproof-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/runonproof-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/runonproof-com/conventions/runonproof-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runonproof-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/runonproof-com/conformance/runonproof-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runonproof-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runonproof-com/llms/runonproof-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runonproof-com-llms.txt
- group: other
  href: https://artifacts.apis.io/runonproof-com/hosts/runonproof-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runonproof-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/runonproof-com/vendors/runonproof-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runonproof-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/runonproof-com/packages/runonproof-com-packages.yml
  title: ''
  type: SDKs
  url: packages/runonproof-com-packages.yml
- group: build
  href: https://artifacts.apis.io/runonproof-com/packages/runonproof-com-packages.yml
  title: ''
  type: Packages
  url: packages/runonproof-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.runonproof.com/docs/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.runonproof.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/runonproof-com/security/runonproof-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runonproof-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runonproof.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runonproof.com/
- group: other
  title: ''
  type: Developers
  url: https://runonproof.com/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runonproof.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.runonproof.com/docs/terms
created: '2026-11-24'
description: RunOnProof provides AI‑enhanced payment decision services that evaluate supplier invoices, contracts and compliance evidence before funds are transferred. The platform integrates with enterprise procurement systems, offering real‑time risk assessments, regulatory checks and verifiable proof of decision for each transaction. It supports multi‑jurisdictional compliance, including US federal, UK and Brazil regulations, and exposes APIs for developers to embed decision logic into their workflows.
json_schemas:
- name: PostV1GbSolutionsCompanyCheckRequest
  property_count: 2
  slug: runonproof-com-post-v1-gb-solutions-company-check-request
jsonld:
- class_count: 1
  name: Runonproof Com Context
  property_count: 2
  slug: runonproof-com-context
layout: provider
modified: '2026-11-24'
name: RunOnProof
nav: Providers
network: true
overview: 'RunOnProof is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Decision AI, and Software-as-a-Service.


  The RunOnProof catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RunOnProof''s developer surface includes API reference, changelog, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: RunOnProof API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: runonproof-com-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 19.5
      score: 12.0
      weight: 0.15
    base: 25.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.8
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.2
    catalog_earned_first_party: 0.0
    catalog_gap: 68.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 34.9
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.8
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RunOnProof Domain Security
  slug: runonproof-com-domain-security
  summary_line: TLSv1.3
slug: runonproof-com
tags:
- Fintech
- Payments
- Decision AI
- Software-as-a-Service
website: https://runonproof.com/
---
