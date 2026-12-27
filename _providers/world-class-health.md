---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    operation_distinctiveness: na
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.vanta.com
  baseurl_source: declared
  description: World Class Health API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: World Class Health API
  slug: world-class-health-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/world-class-health/rules/world-class-health-rules.yml
  title: ''
  type: Spectral
  url: rules/world-class-health-rules.yml
- group: design
  href: https://artifacts.apis.io/world-class-health/json-ld/world-class-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/world-class-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/world-class-health/vocabulary/world-class-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/world-class-health-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/world-class-health/data-model/world-class-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/world-class-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/world-class-health/conformance/world-class-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/world-class-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/world-class-health/a2a/world-class-health-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/world-class-health-a2a.yml
- group: other
  href: https://artifacts.apis.io/world-class-health/hosts/world-class-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/world-class-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/world-class-health/integrations/world-class-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/world-class-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/world-class-health/vendors/world-class-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/world-class-health-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://experience.worldclasshealth.com/register
- group: company
  title: ''
  type: Newsroom
  url: https://www.worldclasshealth.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.vanta.com/docs/quickstart/manage-vanta
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vanta.com/
- group: auth
  href: https://artifacts.apis.io/world-class-health/security/world-class-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/world-class-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.worldclasshealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.worldclasshealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.worldclasshealth.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.worldclasshealth.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/worldclasshealth/trust/38sxeyacn72xa0xbgp4k0
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/worldclasshealth/
created: '2026-12-25'
description: World Class Health is a global concierge health services company operating a Center of Excellence (COE) benefit for self-insured employers, consultants and health plans. It routes employees needing high-cost specialty care (orthopedics, spine, cardiac, bariatric and general surgery, imaging, infusions) to vetted U.S. and international providers, discloses provider pricing against benchmarks, assigns registered-nurse care managers from referral through recovery, and uses an AI-native member platform to identify members before they choose a provider. No public developer API is published on its website.
image: https://cdn.prod.website-files.com/670dac3f1d215564371a7eb9/67648135a73ab0c2d815794e_wch-opengraph.png
json_schemas:
- name: GetV1DocumentsResponse
  property_count: 1
  slug: world-class-health-get-v1-documents-response
- name: GetV1IntegrationsGcpResourceKindsGcpcomputeinstanceResources
  property_count: 1
  slug: world-class-health-get-v1-integrations-gcp-resource-kinds-gcpcomputeinstance-resources
- name: GetV1IntegrationsResponse
  property_count: 4
  slug: world-class-health-get-v1-integrations-response
- name: GetV1IntegrationsSnowflakeResourceKindsSnowflakedatabaseReso
  property_count: 1
  slug: world-class-health-get-v1-integrations-snowflake-resource-kinds-snowflakedatabase-reso
- name: PatchV1IntegrationsIntegrationidResourceKindsResourcekindRes
  property_count: 5
  slug: world-class-health-patch-v1-integrations-integrationid-resource-kinds-resourcekind-res
- name: PutV1ResourcesUserAccountRequest
  property_count: 1
  slug: world-class-health-put-v1-resources-user-account-request
jsonld:
- class_count: 31
  name: World Class Health Context
  property_count: 41
  slug: world-class-health-context
layout: provider
modified: '2026-12-25'
name: World Class Health
nav: Providers
network: true
overview: 'World Class Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Employee Benefits, Centers of Excellence, and Care Navigation.


  The World Class Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  World Class Health''s developer surface includes signup flow, getting-started guide, documentation, engineering blog, support, and 15 more developer resources.'
plans:
- name: World Class Health Plans Pricing
  plan_count: 0
  slug: world-class-health-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: World Class Health Rate Limits
  slug: world-class-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: World Class Health API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 4
  slug: world-class-health-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: World Class Health Authentication
  slug: world-class-health-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: World Class Health Domain Security
  slug: world-class-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: world-class-health
tags:
- Company
- Healthcare
- Employee Benefits
- Centers of Excellence
- Care Navigation
- Surgery
- Medical Travel
website: https://www.worldclasshealth.com/
---
