---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 42.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent setup API allowing coding agents to configure cookie banner and policies without an account.
  name: Privacyboard Agent
  slug: privacyboard-agent
- baseURL: https://privacyboard.io
  baseurl_source: declared
  description: Lets a coding agent set up the cookie banner, privacy policy and cookie policy of the site it is building, without an account. Send only the site's public address and the project's package names, neve
  name: Privacyboard agent setup Agents API
  slug: privacyboard-agent-setup-agents-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/privacyboard-io/plans/privacyboard-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/privacyboard-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/privacyboard-io/rules/privacyboard-io-rules.yml
  title: ''
  type: Spectral
  url: rules/privacyboard-io-rules.yml
- group: design
  href: https://artifacts.apis.io/privacyboard-io/json-ld/privacyboard-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/privacyboard-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/privacyboard-io/vocabulary/privacyboard-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/privacyboard-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/privacyboard-io/data-model/privacyboard-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/privacyboard-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/privacyboard-io/changelog/privacyboard-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/privacyboard-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://privacyboard.io/security
- group: design
  href: https://artifacts.apis.io/privacyboard-io/errors/privacyboard-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/privacyboard-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/privacyboard-io/conformance/privacyboard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/privacyboard-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/privacyboard-io/llms/privacyboard-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/privacyboard-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/privacyboard-io/well-known/privacyboard-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/privacyboard-io-security.txt
- group: agent
  href: https://artifacts.apis.io/privacyboard-io/well-known/privacyboard-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/privacyboard-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/privacyboard-io/hosts/privacyboard-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/privacyboard-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/privacyboard-io/vendors/privacyboard-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/privacyboard-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://privacyboard.io/terms
- group: auth
  title: ''
  type: Security
  url: https://privacyboard.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.privacyboard.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://privacyboard.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://privacyboard.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://privacyboard.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://privacyboard.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://privacyboard.io/docs/getting-started/set-up-with-an-ai-agent
- group: docs
  title: ''
  type: APIReference
  url: https://privacyboard.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/privacyboard-io/security/privacyboard-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/privacyboard-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/privacyboard-io/security/privacyboard-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/privacyboard-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/privacyboard-io/security/privacyboard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/privacyboard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://privacyboard.io/
created: '2026-12-24'
description: Privacyboard provides automated privacy compliance tools for SaaS companies and startups. It generates and maintains GDPR, CCPA, EU AI Act, and other privacy documents such as data processing agreements, sub‑processor lists, and security questionnaires, and offers a privacy center, cookie banner, request handling, breach register, and impact assessments. The service monitors website code, GitHub, and vendor changes to keep records up to date and helps sales teams, DPOs, and privacy leads meet regulatory deadlines.
image: https://privacyboard.io/opengraph-image?78500062a9172bea
json_schemas:
- name: SetupAnswer
  property_count: 10
  slug: privacyboard-io-setup-answer
- name: SetupInput
  property_count: 5
  slug: privacyboard-io-setup-input
jsonld:
- class_count: 3
  name: Privacyboard Io Context
  property_count: 15
  slug: privacyboard-io-context
layout: provider
modified: '2026-12-24'
name: Privacyboard
nav: Providers
network: true
overview: 'Privacyboard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including agent setup Agents API, and 1 more. Tagged areas include Privacy Compliance, Software-as-a-Service, Data Protection, GDPR, and CCPA.


  The Privacyboard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Privacyboard''s developer surface includes changelog, pricing, documentation, engineering blog, getting-started guide, API reference, and 21 more developer resources.'
plans:
- name: Privacyboard Plans Pricing
  plan_count: 3
  slug: privacyboard-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Privacyboard API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: privacyboard-io-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Privacyboard Domain Security
  slug: privacyboard-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Privacyboard Vulnerability Disclosure
  slug: privacyboard-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Privacyboard Trust Center
  slug: privacyboard-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: privacyboard-io
tags:
- Privacy Compliance
- Software-as-a-Service
- Data Protection
- GDPR
- CCPA
- Cookie Banner
- DPIA
- Compliance Monitoring
website: https://privacyboard.io/
---
