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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A cloud-based text-to-speech API. When using the API from within your software or application, you simply send text to the ReadSpeaker speechCloud API servers and receive audio data in the file format
  name: ReadSpeaker Speech Cloud API
  slug: speechcloud-api
- baseURL: https://tts.readspeaker.com
  baseurl_source: declared
  description: ReadSpeaker API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: ReadSpeaker API
  slug: readspeaker-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/readspeaker/rules/readspeaker-rules.yml
  title: ''
  type: Spectral
  url: rules/readspeaker-rules.yml
- group: design
  href: https://artifacts.apis.io/readspeaker/json-ld/readspeaker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/readspeaker-context.jsonld
- group: design
  href: https://artifacts.apis.io/readspeaker/vocabulary/readspeaker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/readspeaker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/readspeaker/data-model/readspeaker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/readspeaker-data-model.yml
- group: design
  href: https://artifacts.apis.io/readspeaker/conformance/readspeaker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/readspeaker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/readspeaker/llms/readspeaker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/readspeaker-llms.txt
- group: auth
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-tts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readspeaker-tts-security.txt
- group: auth
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readspeaker-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-docreader-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readspeaker-docreader-security.txt
- group: auth
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readspeaker-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readspeaker-app-security.txt
- group: auth
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-app-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readspeaker-app-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/readspeaker-api-security.txt
- group: agent
  href: https://artifacts.apis.io/readspeaker/well-known/readspeaker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/readspeaker-well-known.yml
- group: other
  href: https://artifacts.apis.io/readspeaker/hosts/readspeaker-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/readspeaker-hosts.yml
- group: build
  href: https://artifacts.apis.io/readspeaker/integrations/readspeaker-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/readspeaker-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/readspeaker/vendors/readspeaker-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/readspeaker-vendors.yml
- group: build
  href: https://artifacts.apis.io/readspeaker/packages/readspeaker-packages.yml
  title: ''
  type: SDKs
  url: packages/readspeaker-packages.yml
- group: build
  href: https://artifacts.apis.io/readspeaker/packages/readspeaker-packages.yml
  title: ''
  type: Packages
  url: packages/readspeaker-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.readspeaker.com/security/php2shell/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.readspeaker.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.readspeaker.com/sectors/media/
- group: start
  title: ''
  type: Login
  url: https://www.readspeaker.com/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.readspeaker.com/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.readspeaker.com/
- group: commercial
  href: https://artifacts.apis.io/readspeaker/plans/readspeaker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/readspeaker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/readspeaker/rate-limits/readspeaker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/readspeaker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/readspeaker/finops/readspeaker-finops.yml
  title: ''
  type: FinOps
  url: finops/readspeaker-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.readspeaker.com/
- group: auth
  href: https://artifacts.apis.io/readspeaker/security/readspeaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readspeaker-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReadSpeaker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/readspeaker
- group: start
  title: ''
  type: Portal
  url: https://www.readspeaker.com/
- group: other
  title: ''
  type: Products
  url: https://www.readspeaker.com/products/
- group: operate
  title: ''
  type: Support
  url: https://www.readspeaker.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.readspeaker.com/blog/
- group: company
  title: ''
  type: About
  url: https://www.readspeaker.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://www.readspeaker.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.readspeaker.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/readspeaker/privacy/readspeaker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/readspeaker-privacy-policy.yml
coverage:
  checked: '2026-12-20'
  detail: SpeechCloud API documentation provides details but no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.readspeaker.com/products/speechcloud-api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-06'
description: ReadSpeaker is a leading provider of text-to-speech (TTS) technology offering cloud‑based and embedded solutions that enable voice integration across websites, mobile applications, e‑learning platforms, transportation systems, gaming, and enterprise environments. Their SpeechCloud API transforms input text into natural‑sounding audio in numerous languages and voices, delivering output formats such as MP3, WAV, and OGG for seamless incorporation into digital products. The company emphasizes accessibility, AI‑enhanced voice quality, and compliance with data protection standards, serving sectors ranging from education and healthcare to defense and public services.
finops:
- has_sources: false
  method: generated
  name: ReadSpeaker Finops
  primary_unit: request
  service_category: API
  slug: readspeaker-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/readspeaker.png
json_schemas:
- name: PostSynthesizeRequest
  property_count: 2
  slug: readspeaker-post-synthesize-request
jsonld:
- class_count: 1
  name: Readspeaker Context
  property_count: 2
  slug: readspeaker-context
layout: provider
modified: '2026-04-28'
name: ReadSpeaker
nav: Providers
network: true
overview: 'ReadSpeaker is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Text-to-Speech, Speech, Audio, Voice, and Artificial Intelligence.


  The ReadSpeaker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReadSpeaker''s developer surface includes pricing, getting-started guide, documentation, developer portal, support, engineering blog, and 34 more developer resources.'
plans:
- name: ReadSpeaker Plans Pricing
  plan_count: 3
  slug: readspeaker-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: ReadSpeaker Rate Limits
  slug: readspeaker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: ReadSpeaker API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: readspeaker-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 17.9
      score: 16.0
      weight: 0.15
    base: 34.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.29
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.8
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 21.4
  previous_composite: 19.5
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/readspeaker/readspeaker-2026-06-20T192643.png
security:
- kind: domain-security
  name: ReadSpeaker Domain Security
  slug: readspeaker-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: readspeaker
tags:
- Text-to-Speech
- Speech
- Audio
- Voice
- Artificial Intelligence
- Accessibility
website: https://www.readspeaker.com/
---
