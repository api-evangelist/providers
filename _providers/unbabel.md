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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Unbabel Agentic Access
  operation_count: 13
  slug: unbabel-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.unbabel.com/tapi/v2
  baseurl_source: declared
  description: Authenticated customer account information.
  name: Unbabel Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account and balance
    question: What is my current account balance?
  phrasing_ops: 1
  slug: unbabel-account-api
- baseURL: https://api.unbabel.com/tapi/v2
  baseurl_source: declared
  description: Supported source-to-target language combinations.
  name: Unbabel Language Pairs API
  phrasing_intents:
  - id: listLanguagePairs
    intent: List supported language pairs
    question: Which source-to-target language pairs does Unbabel support?
  phrasing_ops: 1
  slug: unbabel-language-pairs-api
- baseURL: https://api.unbabel.com/tapi/v2
  baseurl_source: declared
  description: Pure machine-translation jobs, optionally upgradeable to human review.
  name: Unbabel Machine Translation API
  phrasing_intents:
  - id: listMachineTranslations
    intent: List machine translation jobs
    question: Which machine translation jobs are still in progress?
  - id: createMachineTranslation
    intent: Submit text for machine translation
    question: How do I translate text into another language with no human review?
  - id: getMachineTranslation
    intent: Get a machine translation job
    question: What is the status of a machine translation job?
  - id: upgradeMachineTranslation
    intent: Upgrade a machine translation to human review
    question: How do I get a human-reviewed version of a machine translation?
  phrasing_ops: 4
  slug: unbabel-machine-translation-api
- baseURL: https://api.unbabel.com/tapi/v2
  baseurl_source: declared
  description: Available tones and topics/domains for a translation.
  name: Unbabel Tone and Topic API
  phrasing_intents:
  - id: listTones
    intent: List tones available for translation
    question: What tones like formal or friendly can I choose for a translation?
  - id: listTopics
    intent: List topics for subject-matter context
    question: What topics or domains can I provide for subject-matter context?
  phrasing_ops: 2
  slug: unbabel-tone-and-topic-api
- baseURL: https://api.unbabel.com/tapi/v2
  baseurl_source: declared
  description: Submit and manage AI-plus-human translation jobs.
  name: Unbabel Translation API
  phrasing_intents:
  - id: listTranslations
    intent: List translation jobs
    question: Which translation jobs are still in progress?
  - id: createTranslation
    intent: Submit text for translation
    question: How do I submit a piece of text for translation?
  - id: bulkUpdateTranslations
    intent: Update many translation jobs at once
    question: Can I update several translation jobs in one request?
  - id: getTranslation
    intent: Retrieve a translation job
    question: Where do I get the translated text once a job finishes?
  phrasing_ops: 4
  slug: unbabel-translation-api
- baseURL: https://api.unbabel.com/tapi/v2
  baseurl_source: declared
  description: Billable word count calculation for a block of text.
  name: Unbabel Word Count API
  phrasing_intents:
  - id: calculateWordCount
    intent: Count billable words in text
    question: How many billable words are in a block of text?
  phrasing_ops: 1
  slug: unbabel-word-count-api
artifact_total: 22
collections:
- collection_type: open
  name: Unbabel Translation Account API
  slug: open-unbabel-account-api
- collection_type: open
  name: Unbabel Translation Account Language Pairs API
  slug: open-unbabel-language-pairs-api
- collection_type: open
  name: Unbabel Translation Account Machine Translation API
  slug: open-unbabel-machine-translation-api
- collection_type: open
  name: Unbabel Translation Account Tone and Topic API
  slug: open-unbabel-tone-and-topic-api
- collection_type: open
  name: Unbabel Account Translation API
  slug: open-unbabel-translation-api
- collection_type: open
  name: Unbabel Translation Account Word Count API
  slug: open-unbabel-word-count-api
- collection_type: open
  name: Unbabel Translation API
  slug: open-unbabel
common:
- group: other
  href: https://artifacts.apis.io/unbabel/capabilities/unbabel-capability-edges.yml
  title: Unbabel Business Capability Map
  type: CapabilityMap
  url: capabilities/unbabel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/unbabel/agentic-access/unbabel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unbabel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unbabel/security/unbabel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unbabel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unbabel/security/unbabel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unbabel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unbabel/security/unbabel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unbabel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unbabel/authentication/unbabel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unbabel-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unbabel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unbabel
- group: company
  title: ''
  type: Website
  url: https://unbabel.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.unbabel.com
- group: commercial
  href: https://artifacts.apis.io/unbabel/plans/unbabel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unbabel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unbabel/rate-limits/unbabel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unbabel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unbabel/finops/unbabel-finops.yml
  title: ''
  type: FinOps
  url: finops/unbabel-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://unbabel.com/feed/
- group: other
  href: https://artifacts.apis.io/unbabel/compliance/unbabel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unbabel-compliance.yml
created: '2026-07-03'
description: Unbabel is a Language Operations (LangOps) platform that combines always-on AI translation with on-demand human review to localize customer support, marketing, and other business content at scale. Its long-standing developer surface is the Unbabel Translation API (tapi/v2, base https://api.unbabel.com/tapi/v2), an asynchronous REST API where callers submit text with a source/target language pair, tone, and topic, then retrieve the completed AI-plus-human translation by uid or via a callback. Unbabel also offers a pure machine-translation path (mt_translation) and helper resources for language pairs, tones, topics, word count, and account details. Unbabel has since launched the standalone LLM-based product Widn.AI (its own RESTful API at widn.ai) and, following its combination with TransPerfect, its research and models (TowerLLM, COMET, Widn.AI) now also feed the GlobalLink platform; the tapi/v2 Translation API remains the documented developer surface at developers.unbabel.com.
finops:
- has_sources: true
  method: generated
  name: Unbabel Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: unbabel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unbabel.png
layout: provider
modified: '2026-07-03'
name: Unbabel
nav: Providers
network: true
overview: 'Unbabel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Language Pairs API, Machine Translation API, and 3 more. Tagged areas include Translation, Localization, Language Operations, Lang Ops, and Machine Translation.


  The Unbabel catalog on APIs.io includes 1 Spectral governance ruleset.


  Unbabel''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Unbabel Plans Pricing
  plan_count: 3
  slug: unbabel-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Unbabel Rate Limits
  slug: unbabel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Unbabel API Rules
  rule_count: 64
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 2
  slug: unbabel-rules
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 15.1
      score: 22.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 33.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unbabel/unbabel-2026-09-02T164827.png
security:
- kind: authentication
  name: Unbabel Authentication
  slug: unbabel-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unbabel Domain Security
  slug: unbabel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Unbabel Vulnerability Disclosure
  slug: unbabel-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Unbabel Trust Center
  slug: unbabel-trust-center
  summary_line: ISO 27001, GDPR
slug: unbabel
tags:
- Translation
- Localization
- Language Operations
- Lang Ops
- Machine Translation
- Human-in-the-loop
- Artificial Intelligence
website: https://unbabel.com
---
