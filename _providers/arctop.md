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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://<origin
  baseurl_source: declared
  description: The Arctop API API from Arctop — 1 operation(s) for arctop api.
  name: Arctop Arctop API
  slug: arctop-arctop-api-api
- baseURL: https://<origin
  baseurl_source: declared
  description: The Dev API from Arctop — 6 operation(s) for dev.
  name: Arctop Dev API
  slug: arctop-dev-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/arctop/rules/arctop-rules.yml
  title: ''
  type: Spectral
  url: rules/arctop-rules.yml
- group: design
  href: https://artifacts.apis.io/arctop/json-ld/arctop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arctop-context.jsonld
- group: design
  href: https://artifacts.apis.io/arctop/vocabulary/arctop-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arctop-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arctop/data-model/arctop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arctop-data-model.yml
- group: design
  href: https://artifacts.apis.io/arctop/conformance/arctop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arctop-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arctop/llms/arctop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arctop-llms.txt
- group: agent
  href: https://artifacts.apis.io/arctop/well-known/arctop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arctop-well-known.yml
- group: other
  href: https://artifacts.apis.io/arctop/hosts/arctop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arctop-hosts.yml
- group: other
  href: https://artifacts.apis.io/arctop/vendors/arctop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arctop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arctop.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arctop.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arctop.com/
- group: auth
  href: https://artifacts.apis.io/arctop/security/arctop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arctop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arctop.com
- group: commercial
  href: https://artifacts.apis.io/arctop/terms/arctop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arctop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arctop/privacy/arctop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arctop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arctop/eligibility/arctop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arctop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arctop/ai-preferences/arctop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arctop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arctop/data-license/arctop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arctop-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://arctop.com/.well-known/agent-skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-09-25'
description: Arctop develops brain‑computer interface technology to decode and understand brain activity. The company builds APIs that expose neural data, enabling developers to create applications that interpret human thoughts, emotions, and intentions in real time, advancing healthcare, research, and human‑computer interaction.
image: https://arctop.com/assets/brand/social-card.jpg
json_schemas:
- name: GetApiDevV1GroupMembersResponse
  property_count: 5
  slug: arctop-get-api-dev-v1-group-members-response
- name: GetApiDevV1SessionsIdIdResponse
  property_count: 4
  slug: arctop-get-api-dev-v1-sessions-id-id-response
- name: GetApiDevV1SessionsIdResponse
  property_count: 3
  slug: arctop-get-api-dev-v1-sessions-id-response
- name: PostApiDevV1SessionsCurrentMarkersRequest
  property_count: 3
  slug: arctop-post-api-dev-v1-sessions-current-markers-request
- name: PostApiDevV1SessionsCurrentMarkersResponse
  property_count: 5
  slug: arctop-post-api-dev-v1-sessions-current-markers-response
- name: PostResponse
  property_count: 2
  slug: arctop-post-response
jsonld:
- class_count: 7
  name: Arctop Context
  property_count: 18
  slug: arctop-context
layout: provider
modified: '2026-09-25'
name: Arctop
nav: Providers
network: true
overview: 'Arctop is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Arctop API and Dev API. Tagged areas include Brain-Computer Interface, Neural Data, API Platform, Healthcare, and Research.


  The Arctop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arctop''s developer surface includes documentation and 19 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Arctop API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: arctop-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 12.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 15.6
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 27.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arctop/arctop-2026-10-11T100312.png
security:
- kind: domain-security
  name: Arctop Domain Security
  slug: arctop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arctop
tags:
- Brain-Computer Interface
- Neural Data
- API Platform
- Healthcare
- Research
website: https://arctop.com
---
