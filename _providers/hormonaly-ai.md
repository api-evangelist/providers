---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- baseURL: https://hormonaly.ai
  baseurl_source: declared
  description: 'hormonaly-ai API as documented publicly: 84 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: hormonaly-ai API
  slug: hormonaly-ai-api
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/hormonaly-ai/rate-limits/hormonaly-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hormonaly-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hormonaly-ai/rules/hormonaly-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/hormonaly-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/hormonaly-ai/json-ld/hormonaly-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hormonaly-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/hormonaly-ai/vocabulary/hormonaly-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hormonaly-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hormonaly-ai/data-model/hormonaly-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hormonaly-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/hormonaly-ai/conformance/hormonaly-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hormonaly-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hormonaly-ai/llms/hormonaly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hormonaly-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/hormonaly-ai/well-known/hormonaly-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hormonaly-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hormonaly-ai/well-known/hormonaly-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hormonaly-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hormonaly-ai/hosts/hormonaly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hormonaly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hormonaly-ai/vendors/hormonaly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hormonaly-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hormonaly-ai/security/hormonaly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hormonaly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hormonaly.ai/
created: '2026-11-11'
description: Hormonaly provides applied agentic AI solutions for modern and longevity medicine. Its products include the Helix API for clinical intelligence, E‑Prescribing Agents for drafting prescriptions, and Perceptors LMS for governed medical education. The offerings are targeted at health systems, digital‑health teams, prescribers, compounding pharmacies, telehealth and longevity clinics, as well as medical schools and training programs.
json_schemas:
- name: GetApiV1HelixHealthResponse
  property_count: 3
  slug: hormonaly-ai-get-api-v1-helix-health-response
- name: PostApiV1HelixCompareRequest
  property_count: 1
  slug: hormonaly-ai-post-api-v1-helix-compare-request
- name: PostApiV1HelixQueryRequest
  property_count: 2
  slug: hormonaly-ai-post-api-v1-helix-query-request
- name: PostApiV1HelixQueryResponse
  property_count: 3
  slug: hormonaly-ai-post-api-v1-helix-query-response
- name: PostApiV1ScribeGenerateRequest
  property_count: 4
  slug: hormonaly-ai-post-api-v1-scribe-generate-request
- name: PostCompareRequest
  property_count: 1
  slug: hormonaly-ai-post-compare-request
jsonld:
- class_count: 16
  name: Hormonaly Ai Context
  property_count: 19
  slug: hormonaly-ai-context
layout: provider
modified: '2026-11-11'
name: hormonaly-ai
nav: Providers
network: true
overview: 'hormonaly-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Healthcare, e-Prescribing, Medical Education, and Clinical Decision Support.


  The hormonaly-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 32
rate_limits:
- limit_count: 1
  name: hormonaly-ai Rate Limits
  slug: hormonaly-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: hormonaly-ai API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: hormonaly-ai-rules
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 12.1
      score: 11.1
      weight: 0.15
    base: 20.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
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
    regime: Health
    regime_id: health
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: hormonaly-ai Domain Security
  slug: hormonaly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hormonaly-ai
tags:
- Artificial Intelligence
- Healthcare
- e-Prescribing
- Medical Education
- Clinical Decision Support
- Longevity Medicine
website: https://hormonaly.ai/
---
