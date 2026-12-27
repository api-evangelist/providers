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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: InVintory API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: InVintory API
  slug: invintory-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/invintory/plans/invintory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invintory-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invintory/rules/invintory-rules.yml
  title: ''
  type: Spectral
  url: rules/invintory-rules.yml
- group: design
  href: https://artifacts.apis.io/invintory/json-ld/invintory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/invintory-context.jsonld
- group: design
  href: https://artifacts.apis.io/invintory/vocabulary/invintory-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invintory-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/invintory/data-model/invintory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/invintory-data-model.yml
- group: auth
  href: https://artifacts.apis.io/invintory/security/invintory-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/invintory-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/invintory/conformance/invintory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invintory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invintory/llms/invintory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invintory-llms.txt
- group: auth
  href: https://artifacts.apis.io/invintory/well-known/invintory-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invintory-support-security.txt
- group: auth
  href: https://artifacts.apis.io/invintory/well-known/invintory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invintory-security.txt
- group: auth
  href: https://artifacts.apis.io/invintory/well-known/invintory-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invintory-app-security.txt
- group: auth
  href: https://artifacts.apis.io/invintory/well-known/invintory-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invintory-api-security.txt
- group: agent
  href: https://artifacts.apis.io/invintory/well-known/invintory-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invintory-well-known.yml
- group: other
  href: https://artifacts.apis.io/invintory/hosts/invintory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invintory-hosts.yml
- group: other
  href: https://artifacts.apis.io/invintory/vendors/invintory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invintory-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://invintory.com/pricing/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.invintorywines.com/partners/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.invintorywines.com/partners/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/invintory
- group: auth
  href: https://artifacts.apis.io/invintory/security/invintory-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invintory-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invintory/security/invintory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invintory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invintory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://invintory.com/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invintory.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invintory.com/terms-conditions/
- group: company
  title: ''
  type: Blog
  url: https://invintory.com/blog/
- group: operate
  title: ''
  type: Contact
  url: https://invintory.com/contact/
coverage:
  checked: '2026-12-04'
  detail: The provider's API documentation page https://invintory.com/api/ contains no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://invintory.com/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InVintory is a wine cellar management platform that helps collectors track, organize, and locate their wine collections. Founded by a father‑son duo after a broken bottle sparked the idea, the app offers features such as inventory tracking, valuation, and sharing with wine clubs. It serves both casual enthusiasts and professional sommeliers, providing tools for cataloging bottles, managing cellar space, and accessing expert recommendations.
image: https://res.cloudinary.com/dzygwyzbx/image/upload/v1775074511/invintory_dqmnbh.jpg
json_schemas:
- name: PostPartnersV1WinesActionsScanImageResponse
  property_count: 4
  slug: invintory-post-partners-v1-wines-actions-scan-image-response
- name: PostScanImageResponse
  property_count: 4
  slug: invintory-post-scan-image-response
jsonld:
- class_count: 2
  name: Invintory Context
  property_count: 6
  slug: invintory-context
layout: provider
modified: '2026-12-04'
name: InVintory
nav: Providers
network: true
overview: 'InVintory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wine, Cellar, Inventory, App, and Collectors.


  The InVintory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InVintory''s developer surface includes pricing, API reference, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: InVintory Plans Pricing
  plan_count: 3
  slug: invintory-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: InVintory API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: invintory-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/invintory/invintory-2026-12-08T221108.png
security:
- kind: domain-security
  name: InVintory Domain Security
  slug: invintory-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: InVintory Vulnerability Disclosure
  slug: invintory-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: invintory
tags:
- Wine
- Cellar
- Inventory
- App
- Collectors
website: https://invintory.com/
---
