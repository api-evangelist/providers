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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Esign AI electronic signature services
  name: Esign AI API
  slug: esign-ai-api-2
- description: Esign Ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: Esign Ai API
  slug: esign-ai-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/esign-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/esign-ai/plans/esign-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esign-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/esign-ai/rules/esign-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/esign-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/esign-ai/json-ld/esign-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/esign-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/esign-ai/vocabulary/esign-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/esign-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/esign-ai/data-model/esign-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/esign-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/esign-ai/changelog/esign-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/esign-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/esign-ai/conformance/esign-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/esign-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/esign-ai/llms/esign-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esign-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/esign-ai/hosts/esign-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esign-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/esign-ai/vendors/esign-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esign-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.esign.ai/trust-center/safe
- group: start
  title: ''
  type: SignUp
  url: https://www.esign.ai/zh-CN/service-center/detail/register-and-login
- group: auth
  title: ''
  type: Security
  url: https://www.esign.ai/zh-CN/developer-center/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.esign.ai/protocal/privacyNotice
- group: commercial
  title: ''
  type: Pricing
  url: https://www.esign.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.esign.ai/service-center/detail/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.esign.ai/blog
- group: auth
  href: https://artifacts.apis.io/esign-ai/security/esign-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esign-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esign.ai
coverage:
  checked: '2026-12-13'
  detail: API reference pages are HTML without downloadable OpenAPI or other machine-readable contracts.
  evidence:
  - status: 200
    url: https://www.esign.ai/developer-center/api/mmcjntoocjtwl1frc6kh3k4
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: eSign.AI offers an enterprise eSignature platform that enables organizations to sign legally binding documents in more than 100 countries. The service includes signer identity verification, complete audit trails, and built‑in cross‑border compliance. It provides digital signature, template management, bulk sending, and API integration capabilities for various industries.
json_schemas:
- name: GetEsignglobalV1Oauth2AccesstokenResponse
  property_count: 4
  slug: esign-ai-get-esignglobal-v1-oauth2-accesstoken-response
- name: PostEsignglobalV1Oauth2AccesstokenRequest
  property_count: 5
  slug: esign-ai-post-esignglobal-v1-oauth2-accesstoken-request
- name: PostEsignglobalV1Oauth2AccesstokenResponse
  property_count: 5
  slug: esign-ai-post-esignglobal-v1-oauth2-accesstoken-response
jsonld:
- class_count: 3
  name: Esign Ai Context
  property_count: 9
  slug: esign-ai-context
layout: provider
modified: '2026-12-13'
name: Esign Ai
nav: Providers
network: true
overview: 'Esign Ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Signature, Identity Verification, Cross-Border Compliance, Enterprise Software, and Digital Signature.


  The Esign Ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Esign Ai''s developer surface includes changelog, signup flow, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Esign Ai Plans Pricing
  plan_count: 4
  slug: esign-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Esign Ai API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: esign-ai-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 17.9
      score: 22.7
      weight: 0.15
    base: 32.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 21.1
    developer_ergonomics: 8.6
    discoverability: 60.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Esign Ai Domain Security
  slug: esign-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: esign-ai
tags:
- E-Signature
- Identity Verification
- Cross-Border Compliance
- Enterprise Software
- Digital Signature
- API Integration
- AI Assistant
website: https://esign.ai
---
