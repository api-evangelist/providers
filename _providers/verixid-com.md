---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for submitting and verifying digital fingerprints via VerixID.
  name: VerixID API
  slug: verixid-api
- baseURL: https://api.verixid.com
  baseurl_source: declared
  description: VeriXID API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VeriXID API
  slug: verixid-com-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/verixid-com/plans/verixid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verixid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verixid-com/rules/verixid-com-rules.yml
  title: ''
  type: Spectral
  url: rules/verixid-com-rules.yml
- group: design
  href: https://artifacts.apis.io/verixid-com/json-ld/verixid-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verixid-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/verixid-com/vocabulary/verixid-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verixid-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/verixid-com/data-model/verixid-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verixid-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/verixid-com/conformance/verixid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verixid-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verixid-com/llms/verixid-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verixid-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/verixid-com/well-known/verixid-com-web-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verixid-com-web-security.txt
- group: auth
  href: https://artifacts.apis.io/verixid-com/well-known/verixid-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verixid-com-security.txt
- group: auth
  href: https://artifacts.apis.io/verixid-com/well-known/verixid-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verixid-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/verixid-com/well-known/verixid-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verixid-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/verixid-com/hosts/verixid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verixid-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/verixid-com/vendors/verixid-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verixid-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://verixid.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://verixid.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verixid
- group: auth
  href: https://artifacts.apis.io/verixid-com/security/verixid-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verixid-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verixid-com/security/verixid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verixid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verixid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://verixid.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://verixid.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://verixid.com/learn/
- group: commercial
  title: ''
  type: Pricing
  url: https://verixid.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verixid.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verixid.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://verixid.com/contact/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract could be found despite accessible API documentation.
  evidence:
  - status: 404
    url: https://api.verixid.com/openapi.json
  - status: 404
    url: https://api.verixid.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: VeriXID provides a mathematically provable digital ownership verification system that allows users to prove file integrity and ownership without exposing the file contents. Leveraging cryptographic proofs, VeriXID offers a zero‑custody trust infrastructure for digital assets, enabling secure verification for legal, business, and AI‑driven applications. The platform emphasizes privacy, no‑account usage, and free access, positioning itself as a foundational layer for digital trust.
image: https://verixid.com/assets/images/og-image-min.png
json_schemas:
- name: GetResponse
  property_count: 4
  slug: verixid-com-get-response
- name: PostSubmitRequest
  property_count: 1
  slug: verixid-com-post-submit-request
jsonld:
- class_count: 2
  name: Verixid Com Context
  property_count: 5
  slug: verixid-com-context
layout: provider
modified: '2026-11-27'
name: VeriXID
nav: Providers
network: true
overview: 'VeriXID is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Trust, Cryptography, Verification, and Privacy.


  The VeriXID catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VeriXID''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, support, and 20 more developer resources.'
plans:
- name: VeriXID Plans Pricing
  plan_count: 2
  slug: verixid-com-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: VeriXID API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: verixid-com-rules
score:
  band: thin
  composite: 38.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 35.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.97
  coverage:
    artifact_dirs: 18
    catalog_earned: 64.8
    catalog_earned_first_party: 8.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.0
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VeriXID Domain Security
  slug: verixid-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: VeriXID Vulnerability Disclosure
  slug: verixid-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verixid-com
tags:
- Company
- Digital Trust
- Cryptography
- Verification
- Privacy
website: https://verixid.com/
---
