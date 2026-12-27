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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Immortals Agentic Access
  operation_count: 2
  slug: immortals-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://immortals.com
  baseurl_source: declared
  description: Public product catalog API for Immortals storefront
  name: Immortals Catalog API
  slug: immortals-catalog-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/immortals/capabilities/immortals-capability-edges.yml
  title: Immortals Business Capability Map
  type: CapabilityMap
  url: capabilities/immortals-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/immortals/agentic-access/immortals-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/immortals-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/immortals/rules/immortals-rules.yml
  title: ''
  type: Spectral
  url: rules/immortals-rules.yml
- group: design
  href: https://artifacts.apis.io/immortals/json-ld/immortals-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/immortals-context.jsonld
- group: design
  href: https://artifacts.apis.io/immortals/vocabulary/immortals-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/immortals-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/immortals/data-model/immortals-data-model.yml
  title: ''
  type: DataModel
  url: data-model/immortals-data-model.yml
- group: design
  href: https://artifacts.apis.io/immortals/errors/immortals-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/immortals-problem-types.yml
- group: design
  href: https://artifacts.apis.io/immortals/conformance/immortals-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immortals-conformance.yml
- group: agent
  href: https://artifacts.apis.io/immortals/llms/immortals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immortals-llms.txt
- group: agent
  href: https://artifacts.apis.io/immortals/well-known/immortals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/immortals-well-known.yml
- group: other
  href: https://artifacts.apis.io/immortals/hosts/immortals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/immortals-hosts.yml
- group: other
  href: https://artifacts.apis.io/immortals/vendors/immortals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/immortals-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://immortals.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://id.immortals.com/signup?callbackURL=https%3A%2F%2Fapp.immortals.com%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://immortals.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://immortals.com/blogs/news
- group: start
  title: ''
  type: GettingStarted
  url: https://changelog.immortals.com/onboarding-refresh
- group: auth
  href: https://artifacts.apis.io/immortals/security/immortals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immortals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://immortals.com
created: '2026-12-04'
description: Immortals, founded by Bryan Johnson and Kate Tolo, offers longevity medicine and biomarker testing services. The company provides prescription weight‑loss and peptide treatments, a suite of health‑signal monitoring tools, and a subscription model for personalized longevity protocols. Immortals aims to extend human healthspan through advanced therapeutics and data‑driven health insights.
image: http://immortals.com/cdn/shop/files/Social_Share_Image.png?v=1779927242
json_schemas:
- name: AjaxProduct
  property_count: 16
  slug: immortals-ajax-product
- name: CatalogResponse
  property_count: 1
  slug: immortals-catalog-response
jsonld:
- class_count: 6
  name: Immortals Context
  property_count: 28
  slug: immortals-context
layout: provider
modified: '2026-12-04'
name: Immortals
nav: Providers
network: true
overview: 'Immortals is listed with 1 API on the [APIs.io](https://apis.io/) network: Catalog API. Tagged areas include Company, Longevity, Medicine, Biomarker, and Health.


  The Immortals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Immortals'' developer surface includes signup flow, getting-started guide, and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Immortals API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: immortals-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 12.1
      score: 17.8
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/immortals/immortals-2026-12-08T220148.png
security:
- kind: domain-security
  name: Immortals Domain Security
  slug: immortals-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: immortals
tags:
- Company
- Longevity
- Medicine
- Biomarker
- Health
website: https://immortals.com
---
