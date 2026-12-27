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
    consent_identity: false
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
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Pylon SEO platform providing site audit and SEO data.
  name: Pylon SEO API
  slug: pylon-seo-api
- baseURL: https://api.pylonseo.io
  baseurl_source: declared
  description: 'Pylon SEO API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Pylon SEO API
  slug: pylonseo-io-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/pylonseo-io/capabilities/pylonseo-io-capability-edges.yml
  title: Pylon SEO Business Capability Map
  type: CapabilityMap
  url: capabilities/pylonseo-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pylonseo-io/plans/pylonseo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pylonseo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pylonseo-io/rules/pylonseo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/pylonseo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/pylonseo-io/json-ld/pylonseo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pylonseo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/pylonseo-io/vocabulary/pylonseo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pylonseo-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pylonseo-io/data-model/pylonseo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pylonseo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/pylonseo-io/conformance/pylonseo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pylonseo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pylonseo-io/llms/pylonseo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pylonseo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pylonseo-io/well-known/pylonseo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pylonseo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pylonseo-io/hosts/pylonseo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pylonseo-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pylonseo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pylonseo.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pylonseo.io/pricing
- group: start
  title: ''
  type: Login
  url: https://pylonseo.io/login
- group: docs
  title: ''
  type: Documentation
  url: https://pylonseo.io/docs
- group: company
  title: ''
  type: Blog
  url: https://pylonseo.io/blog
- group: auth
  href: https://artifacts.apis.io/pylonseo-io/security/pylonseo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pylonseo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pylonseo.io/
created: '2026-11-22'
description: Pylon SEO is an AI-native SEO platform built by Bytenovo that provides technical audits, AI visibility scoring, keyword research, rank tracking, and competitor analysis. The service respects robots.txt, offers a freemium tier, and emphasizes transparent measurement with clear labeling of estimated versus measured data. It serves agencies and in‑house teams with API access for automation.
image: https://pylonseo.io/v1/assets/3421af5b-f045-47b2-9b03-276d6359a408/content
json_schemas:
- name: PostV1ScanRequest
  property_count: 1
  slug: pylonseo-io-post-v1-scan-request
- name: PostV1ScanResponse
  property_count: 3
  slug: pylonseo-io-post-v1-scan-response
- name: PostWebhooksPylonRequest
  property_count: 6
  slug: pylonseo-io-post-webhooks-pylon-request
jsonld:
- class_count: 3
  name: Pylonseo Io Context
  property_count: 8
  slug: pylonseo-io-context
layout: provider
modified: '2026-11-22'
name: Pylon SEO
nav: Providers
network: true
overview: 'Pylon SEO is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Marketing, Software-as-a-Service, and Platform.


  The Pylon SEO catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pylon SEO''s developer surface includes pricing, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Pylon SEO Plans Pricing
  plan_count: 3
  slug: pylonseo-io-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pylon SEO API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pylonseo-io-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 32.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pylon SEO Domain Security
  slug: pylonseo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pylonseo-io
tags:
- SEO
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Platform
website: https://pylonseo.io/
---
