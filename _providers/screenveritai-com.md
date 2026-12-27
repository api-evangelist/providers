---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: ScreenVeritAI Agentic Access
  operation_count: 22
  slug: screenveritai-com-agentic-access
  summary_line: 22 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The Account API from ScreenVeritAI, for account.
  name: ScreenVeritAI Account API
  slug: screenveritai-com-account-api
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The API Keys API from ScreenVeritAI, for api keys.
  name: ScreenVeritAI API Keys API
  slug: screenveritai-com-api-keys-api
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The Batch API from ScreenVeritAI, for batch.
  name: ScreenVeritAI Batch API
  slug: screenveritai-com-batch-api
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The Business Verification API from ScreenVeritAI, for business verification.
  name: ScreenVeritAI Business Verification API
  slug: screenveritai-com-business-verification-api
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The Coverage API from ScreenVeritAI, for coverage.
  name: ScreenVeritAI Coverage API
  slug: screenveritai-com-coverage-api
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The Crypto Address Screening API from ScreenVeritAI, for crypto address screening.
  name: ScreenVeritAI Crypto Address Screening API
  slug: screenveritai-com-crypto-address-screening-api
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The Health API from ScreenVeritAI, for health.
  name: ScreenVeritAI Health API
  slug: screenveritai-com-health-api
- baseURL: https://screenveritai.com/api/v1
  baseurl_source: declared
  description: The Search API from ScreenVeritAI, for search.
  name: ScreenVeritAI Search API
  slug: screenveritai-com-search-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/screenveritai-com/agentic-access/screenveritai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/screenveritai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/screenveritai-com/plans/screenveritai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenveritai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenveritai-com/rules/screenveritai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/screenveritai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/screenveritai-com/json-ld/screenveritai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/screenveritai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/screenveritai-com/vocabulary/screenveritai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screenveritai-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/screenveritai-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/screenveritai-com/data-model/screenveritai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/screenveritai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/screenveritai-com/conventions/screenveritai-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/screenveritai-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/screenveritai-com/conventions/screenveritai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/screenveritai-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/screenveritai-com/authentication/screenveritai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screenveritai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/screenveritai-com/errors/screenveritai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/screenveritai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/screenveritai-com/conformance/screenveritai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenveritai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/screenveritai-com/llms/screenveritai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenveritai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/screenveritai-com/hosts/screenveritai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/screenveritai-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenveritai.com/en/terms
- group: auth
  title: ''
  type: Security
  url: https://screenveritai.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenveritai.com/en/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://screenveritai.com/en/developers/changelog
- group: company
  title: ''
  type: Blog
  url: https://screenveritai.com/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://screenveritai.com/en/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://screenveritai.com/en/developers/reference
- group: auth
  href: https://artifacts.apis.io/screenveritai-com/security/screenveritai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/screenveritai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/screenveritai-com/security/screenveritai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenveritai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenveritai.com
- group: docs
  title: ''
  type: Documentation
  url: https://screenveritai.com/en/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://screenveritai.com/en/pricing
created: '2026-12-23'
description: ScreenVeritAI, operated by QKI Analytics Spółka z ograniczoną odpowiedzialnością, provides an EU‑hosted sanctions screening platform. It offers checks against major sanctions regimes (OFAC, EU, UN, UK), PEP/RCA, criminal watchlists and adverse media, delivering point‑in‑time evidence and exportable reports. The REST API supports name submission, job polling, result retrieval, and batch processing via CSV or XLSX files.
image: https://screenveritai.com/images/platform-preview.png
json_schemas:
- name: AccountResponse
  property_count: 11
  slug: screenveritai-com-account-response
- name: BatchJobResponse
  property_count: 11
  slug: screenveritai-com-batch-job-response
- name: CreateAPIKeyResponse
  property_count: 12
  slug: screenveritai-com-create-apikey-response
- name: CreditsResponse
  property_count: 7
  slug: screenveritai-com-credits-response
- name: SearchRequest
  property_count: 12
  slug: screenveritai-com-search-request
- name: SearchResult
  property_count: 31
  slug: screenveritai-com-search-result
jsonld:
- class_count: 30
  name: Screenveritai Com Context
  property_count: 132
  slug: screenveritai-com-context
layout: provider
modified: '2026-12-23'
name: ScreenVeritAI
nav: Providers
network: true
overview: 'ScreenVeritAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, API Keys API, Batch API, and 5 more. Tagged areas include Company, RegTech, Sanctions, Compliance, and Screening.


  The ScreenVeritAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ScreenVeritAI''s developer surface includes authentication, changelog, engineering blog, getting-started guide, API reference, documentation, pricing, and 19 more developer resources.'
plans:
- name: ScreenVeritAI Plans Pricing
  plan_count: 3
  slug: screenveritai-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: ScreenVeritAI API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 10
  slug: screenveritai-com-rules
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.31
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ScreenVeritAI Authentication
  slug: screenveritai-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ScreenVeritAI Domain Security
  slug: screenveritai-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: ScreenVeritAI Trust Center
  slug: screenveritai-com-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: screenveritai-com-crypto-address-screening
  slug: screenveritai-com-crypto-address-screening
  url: https://artifacts.apis.io/screenveritai-com/skills/screenveritai-com-crypto-address-screening.md
- name: screenveritai-com-manage-api-keys
  slug: screenveritai-com-manage-api-keys
  url: https://artifacts.apis.io/screenveritai-com/skills/screenveritai-com-manage-api-keys.md
- name: screenveritai-com-manage-search
  slug: screenveritai-com-manage-search
  url: https://artifacts.apis.io/screenveritai-com/skills/screenveritai-com-manage-search.md
slug: screenveritai-com
tags:
- Company
- RegTech
- Sanctions
- Compliance
- Screening
website: https://screenveritai.com
---
