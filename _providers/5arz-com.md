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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Proof‑of‑human service API providing human verification and credential issuance.
  name: 5arz Proof-of-Human API
  slug: 5arz-proof-of-human-api
- baseURL: https://api.5arz.com
  baseurl_source: declared
  conformant_ops: 6
  description: '5arz is the proof-of-human layer for the internet. It issues **Proof-of-Human-Fulfillment (PoHF)** credentials: ES256-signed JWTs asserting that a real, ID-verified, live human — not a bot or AI agent'
  name: 5arz Proof-of-Human API API
  slug: 5arz-proof-of-human-api-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/5arz-com/rules/5arz-com-rules.yml
  title: ''
  type: Spectral
  url: rules/5arz-com-rules.yml
- group: design
  href: https://artifacts.apis.io/5arz-com/json-ld/5arz-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/5arz-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/5arz-com/vocabulary/5arz-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/5arz-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/5arz-com/conformance/5arz-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/5arz-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/5arz-com/plans/5arz-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/5arz-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/5arz-com/data-model/5arz-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/5arz-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://5arz.com/terms
- group: design
  href: https://artifacts.apis.io/5arz-com/errors/5arz-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/5arz-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/5arz-com/llms/5arz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/5arz-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/5arz-com/well-known/5arz-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/5arz-com-security.txt
- group: agent
  href: https://artifacts.apis.io/5arz-com/well-known/5arz-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/5arz-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/5arz-com/hosts/5arz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/5arz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/5arz-com/vendors/5arz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/5arz-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://5arz.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://5arz.com/terms
- group: operate
  title: ''
  type: Support
  url: https://5arz.com/help
- group: build
  title: ''
  type: SDKs
  url: https://5arz.com/sdk/sarz.js
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://5arz.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://5arz.com/pricing
- group: start
  title: ''
  type: Login
  url: https://5arz.com/signin
- group: docs
  title: ''
  type: APIReference
  url: https://5arz.com/docs
- group: auth
  href: https://artifacts.apis.io/5arz-com/security/5arz-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/5arz-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/5arz-com/security/5arz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/5arz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://5arz.com/
- group: commercial
  href: https://artifacts.apis.io/5arz-com/terms/5arz-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/5arz-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/5arz-com/privacy/5arz-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/5arz-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/5arz-com/eligibility/5arz-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/5arz-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/5arz-com/ai-preferences/5arz-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/5arz-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/5arz-com/data-license/5arz-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/5arz-com-data-license.yml
created: '2026-10-31'
description: 5arz provides a proof‑of‑human service that verifies a real person behind online interactions. Their platform offers APIs to confirm human presence, Know‑Your‑Agent verification, and human‑labeled data for AI agents. Built as a free, privacy‑first solution, 5arz signs cryptographic seals proving personhood without storing personal data. The company targets developers, businesses, and AI platforms needing trustworthy human verification, offering documentation, pricing, and support openly.
image: https://5arz.com/assets/og/home.jpg
json_schemas:
- name: Credential
  property_count: 7
  slug: 5arz-com-credential
- name: HolderJwk
  property_count: 4
  slug: 5arz-com-holder-jwk
jsonld:
- class_count: 3
  name: 5Arz Com Context
  property_count: 14
  slug: 5arz-com-context
layout: provider
modified: '2026-10-31'
name: 5arz
nav: Providers
network: true
overview: '5arz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Proof-of-Human API API, and 1 more. Tagged areas include Human Verification, Artificial Intelligence, Privacy, Developer Tools, and Authentication.


  The 5arz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  5arz''s developer surface includes support, pricing, API reference, and 26 more developer resources.'
plans:
- name: 5arz Plans Pricing
  plan_count: 4
  slug: 5arz-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: 5arz API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: 5arz-com-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/5arz-com/5arz-com-2026-12-08T090703.png
security:
- kind: domain-security
  name: 5arz Domain Security
  slug: 5arz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 5arz Vulnerability Disclosure
  slug: 5arz-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 5arz-com
tags:
- Human Verification
- Artificial Intelligence
- Privacy
- Developer Tools
- Authentication
website: https://5arz.com/
---
