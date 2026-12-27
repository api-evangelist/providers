---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: paginated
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.verifox.ai
  baseurl_source: declared
  description: Verifox AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Verifox AI API
  slug: verifox-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/verifox-ai/plans/verifox-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verifox-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verifox-ai/rules/verifox-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/verifox-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/verifox-ai/json-ld/verifox-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verifox-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/verifox-ai/vocabulary/verifox-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifox-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/verifox-ai/data-model/verifox-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verifox-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/verifox-ai/authentication/verifox-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifox-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/verifox-ai/conformance/verifox-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifox-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verifox-ai/llms/verifox-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifox-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/verifox-ai/well-known/verifox-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifox-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifox-ai/hosts/verifox-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifox-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/verifox-ai/vendors/verifox-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verifox-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/verifox-ai/packages/verifox-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/verifox-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/verifox-ai/packages/verifox-ai-packages.yml
  title: ''
  type: Packages
  url: packages/verifox-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verifox.ai/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://verifox.ai/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verifox.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://verifox.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://verifox.ai/login
- group: company
  title: ''
  type: Blog
  url: https://verifox.ai/blog
- group: auth
  href: https://artifacts.apis.io/verifox-ai/security/verifox-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verifox-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verifox-ai/security/verifox-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifox-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifox.ai/
created: '2026-11-27'
description: Verifox AI provides an email verification platform that checks email addresses using nine comprehensive checks, including syntax validation, DNS and MX record verification, SMTP mailbox existence, disposable and role account detection, domain age analysis, and AI‑powered confidence scoring. The service offers both real‑time API endpoints and bulk CSV processing for businesses to improve deliverability, reduce bounce rates, and comply with GDPR and CCPA regulations. It also includes tools such as email finder, domain extractor, and random email generators, all accessible via a documented API and developer portal.
image: https://verifox.ai/og/home.jpg
json_schemas:
- name: GetV1ApiKeysAnalyticsResponse
  property_count: 3
  slug: verifox-ai-get-v1-api-keys-analytics-response
- name: GetV1EmailFinderJobidResponse
  property_count: 7
  slug: verifox-ai-get-v1-email-finder-jobid-response
- name: GetV1EmailValidationBulkJobidProgressResponse
  property_count: 10
  slug: verifox-ai-get-v1-email-validation-bulk-jobid-progress-response
- name: GetV1EmailValidationEmailResponse
  property_count: 2
  slug: verifox-ai-get-v1-email-validation-email-response
- name: PostV1EmailValidationBulkRequest
  property_count: 2
  slug: verifox-ai-post-v1-email-validation-bulk-request
- name: PostV1EmailValidationResponse
  property_count: 14
  slug: verifox-ai-post-v1-email-validation-response
jsonld:
- class_count: 13
  name: Verifox Ai Context
  property_count: 39
  slug: verifox-ai-context
layout: provider
modified: '2026-11-27'
name: Verifox AI
nav: Providers
network: true
overview: 'Verifox AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Verification, B2B SaaS, Privacy, and Marketing.


  The Verifox AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verifox AI''s developer surface includes authentication, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Verifox AI Plans Pricing
  plan_count: 3
  slug: verifox-ai-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Verifox AI API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: verifox-ai-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 35.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.89
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Verifox AI Authentication
  slug: verifox-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Verifox AI Domain Security
  slug: verifox-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verifox AI Vulnerability Disclosure
  slug: verifox-ai-vulnerability-disclosure
  summary_line: no policy recorded
slug: verifox-ai
tags:
- Email Verification
- B2B SaaS
- Privacy
- Marketing
website: https://verifox.ai/
---
