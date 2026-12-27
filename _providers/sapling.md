---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Self-serve signup
  onboarding: self-serve
  pricing: free-trial
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 2
  name: Sapling Agentic Access
  operation_count: 116
  slug: sapling-agentic-access
  summary_line: 116 operations · 100 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.sapling.ai
  baseurl_source: declared
  description: API key status, usage and quota reporting.
  name: Sapling Account API
  phrasing_intents:
  - id: sapling_account_status
    intent: Check whether my API key is billable
    question: Is my API key blocked from making billable calls?
  - id: sapling_account_status_post
    intent: Check a key sent in a JSON body
    question: Can I send my API key in the body instead of the header?
  - id: sapling_api_endpoint_usage
    intent: Report characters per endpoint over time
    question: How many characters have I used on each endpoint this month?
  - id: sapling_api_quota_usage
    intent: Summarize quota and usage
    question: How close am I to my quota?
  - id: sapling_api_usage
    intent: Report characters and cost over time
    question: What is my total character usage and cost this month?
  - id: sapling_api_user_activity
    intent: Report suggestion edits and active users
    question: How many edits did users accept or ignore?
  phrasing_ops: 6
  slug: sapling-account-api
- baseURL: https://api.sapling.ai
  baseurl_source: declared
  description: Tone, sentiment, readability, quality, SEO, classification, extraction, style-guide compliance, and inclusive language.
  name: Sapling Analysis API
  phrasing_intents:
  - id: sapling_classify
    intent: Classify text into custom labels
    question: How do I label a customer email as positive, negative or neutral without training data?
  - id: sapling_extract
    intent: Extract structured fields from text
    question: Can I pull invoice numbers and amounts out of an unstructured text?
  - id: sapling_extract_file
    intent: Extract fields from an uploaded document
    question: How do I extract fields from a PDF or Word document I upload?
  - id: sapling_inclusive
    intent: Check text for inclusive language
    question: Does this text use gendered or ableist language?
  - id: sapling_quality
    intent: Score writing quality
    question: How well is a piece of writing written, from 1 to 5?
  - id: sapling_sentiment
    intent: Classify sentiment of text
    question: Is this customer review positive, neutral or negative?
  - id: sapling_seo
    intent: Analyze text for SEO and generate metadata
    question: How can I get title and meta description suggestions for an article?
  - id: sapling_readability_statistics
    intent: Compute readability statistics
    question: What grade level and reading time does this text have?
  phrasing_ops: 14
  slug: sapling-analysis-api
- baseURL: https://api.sapling.ai
  baseurl_source: declared
  description: AI-content, language, PII, named-entity, and unsafe-content detection.
  name: Sapling Detection API
  phrasing_intents:
  - id: sapling_ai_detect
    intent: Score text for AI generation
    question: How likely is this text to have been written by AI?
  - id: sapling_aidetect_docx
    intent: Detect AI in a Word document
    question: Can I upload a .docx file and detect AI-generated text in it?
  - id: sapling_aidetect_file
    intent: Detect AI text in an uploaded document
    question: How do I check whether the text in a document I uploaded was AI-generated?
  - id: sapling_detect_language
    intent: Detect the language of text
    question: What language is this text written in?
  - id: sapling_ner
    intent: Find named entities in text
    question: Who are the people, organizations and locations mentioned in a text?
  - id: sapling_aidetect_pdf
    intent: Detect AI-generated text in a PDF
    question: Can I check whether a PDF I have was written by AI?
  - id: sapling_detect_pii
    intent: Detect and redact personally identifiable information
    question: Where are emails, phone numbers and credit card numbers in my text?
  - id: sapling_profanity
    intent: Flag profanity in text
    question: Which words in this text are profane?
  phrasing_ops: 10
  slug: sapling-detection-api
- baseURL: https://api.sapling.ai
  baseurl_source: declared
  description: PDF/Word text extraction and text chunking.
  name: Sapling Files API
  phrasing_intents:
  - id: sapling_chunk_html
    intent: Split HTML into chunks
    question: How do I split an HTML page into chunks for embedding?
  - id: sapling_chunk_text
    intent: Split plain text into overlapping chunks
    question: How do I break a long plain-text document into overlapping chunks under a character limit?
  - id: sapling_docx_to_text
    intent: Extract text from a Word document
    question: How do I turn a Word document into plain text?
  - id: sapling_pdf_to_text
    intent: Extract text from a PDF
    question: How do I pull clean text out of a PDF, fixing line breaks and hyphens?
  phrasing_ops: 4
  slug: sapling-files-api
- baseURL: https://api.sapling.ai
  baseurl_source: declared
  description: Text rewriting, summarization, translation, and completion.
  name: Sapling Generation API
  phrasing_intents:
  - id: sapling_autocomplete
    intent: Predict the next words of a sentence
    question: How do I autocomplete a sentence a user is typing?
  - id: sapling_accept_completion
    intent: Record that a suggested completion was accepted
    question: How do I tell the autocomplete tool that the user accepted a suggestion?
  - id: sapling_summarize_file
    intent: Summarize an uploaded document
    question: How do I summarize a PDF or Word document I upload?
  - id: sapling_paraphrase
    intent: Rewrite text with a transformation (deprecated)
    question: Can I paraphrase text with the older paraphrase endpoint?
  - id: sapling_rephrase
    intent: Rephrase text into alternative phrasings
    question: How do I get several rewordings of a sentence?
  - id: sapling_sentence_split
    intent: Break run-on sentences into shorter ones
    question: How do I fix a long run-on sentence?
  - id: sapling_simplify
    intent: Rewrite text in plain language
    question: How do I make a text easier to read at a grade-school level?
  - id: sapling_summarize
    intent: Summarize a long text or email thread
    question: How do I get a concise summary of a long web page or email thread?
  phrasing_ops: 9
  slug: sapling-generation-api
- baseURL: https://api.sapling.ai
  baseurl_source: declared
  description: Grammar and spelling correction.
  name: Sapling Proofreading API
  phrasing_intents:
  - id: sapling_list_custom_filters
    intent: List my custom filters
    question: Which suggestions am I suppressing with my custom filters?
  - id: sapling_add_custom_filter
    intent: Suppress a suggestion
    question: How do I stop a suggestion from changing one word into another?
  - id: sapling_delete_custom_filter
    intent: Delete a custom filter
    question: How do I remove a suggestion suppression filter?
  - id: sapling_list_custom_mappings
    intent: List my custom mappings
    question: Which custom word mappings have I defined?
  - id: sapling_add_custom_mapping
    intent: Add a custom word mapping
    question: How do I suggest a replacement whenever a word appears?
  - id: sapling_delete_custom_mapping
    intent: Delete a custom mapping
    question: How do I remove a custom word mapping?
  - id: sapling_list_dictionary
    intent: List my custom dictionary words
    question: Which words are in my custom dictionary?
  - id: sapling_add_dictionary_entry
    intent: Add a word to the custom dictionary
    question: How do I make the grammar checker accept a word as correct?
  phrasing_ops: 13
  slug: sapling-proofreading-api
- baseURL: https://api.sapling.ai
  baseurl_source: declared
  conformant_ops: 2
  description: Health and version probes (no API key).
  name: Sapling Service API
  phrasing_intents:
  - id: sapling_liveness
    intent: Check that the API process is up
    question: Is the Sapling API process running right now?
  - id: sapling_version
    intent: Get the server version
    question: Which release and build is the API server on?
  phrasing_ops: 2
  slug: sapling-service-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/sapling/capabilities/sapling-capability-edges.yml
  title: Sapling Business Capability Map
  type: CapabilityMap
  url: capabilities/sapling-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/sapling/well-known/sapling-sapling-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sapling-sapling-security.txt
- group: agent
  href: https://artifacts.apis.io/sapling/agentic-access/sapling-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sapling-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sapling/rate-limits/sapling-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sapling-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sapling/plans/sapling-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sapling-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sapling/rules/sapling-rules.yml
  title: ''
  type: Spectral
  url: rules/sapling-rules.yml
- group: design
  href: https://artifacts.apis.io/sapling/json-ld/sapling-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sapling-context.jsonld
- group: design
  href: https://artifacts.apis.io/sapling/vocabulary/sapling-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sapling-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sapling/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sapling/data-model/sapling-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sapling-data-model.yml
- group: design
  href: https://artifacts.apis.io/sapling/components/sapling-components.yml
  title: ''
  type: Components
  url: components/sapling-components.yml
- group: auth
  title: ''
  type: Compliance
  url: https://sapling.ai/security
- group: auth
  href: https://artifacts.apis.io/sapling/authentication/sapling-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sapling-authentication.yml
- group: design
  href: https://artifacts.apis.io/sapling/errors/sapling-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sapling-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sapling/conformance/sapling-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sapling-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sapling/llms/sapling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sapling-llms.txt
- group: agent
  href: https://artifacts.apis.io/sapling/well-known/sapling-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sapling-well-known.yml
- group: other
  href: https://artifacts.apis.io/sapling/hosts/sapling-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sapling-hosts.yml
- group: other
  href: https://artifacts.apis.io/sapling/vendors/sapling-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sapling-vendors.yml
- group: build
  href: https://artifacts.apis.io/sapling/packages/sapling-packages.yml
  title: ''
  type: Packages
  url: packages/sapling-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://sapling.statuspage.io
- group: auth
  title: ''
  type: Security
  url: https://sapling.ai/security
- group: build
  title: ''
  type: SDKs
  url: https://sapling.ai/llm/libraries
- group: operate
  title: ''
  type: ChangeLog
  url: https://sapling.ai/security/changelog
- group: auth
  href: https://artifacts.apis.io/sapling/security/sapling-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sapling-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sapling/security/sapling-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sapling-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sapling/security/sapling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapling-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sapling.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sapling.ai/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://sapling.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://sapling.ai/docs/api/
- group: operate
  title: ''
  type: Support
  url: https://sapling.ai/docs/help/
- group: company
  title: ''
  type: Blog
  url: https://sapling.ai/devblog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/saplingai
- group: commercial
  title: ''
  type: Pricing
  url: https://sapling.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sapling.ai/user/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sapling.ai/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sapling.ai/privacy
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/20248607-4e2eafd4-e941-4d52-88a8-b4bb90c1d26a?action=collection%2Ffork&collection-url=entityId%3D20248607-4e2eafd4-e941-4d52-88a8-b4bb90c1d26a%26entityType%3Dcollection%26workspaceId%3Dcea8d224-5c5e-4604-a8f6-46f228f46f78
- group: commercial
  href: https://artifacts.apis.io/sapling/terms/sapling-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sapling-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sapling/privacy/sapling-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sapling-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sapling/compliance/sapling-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sapling-compliance.yml
- group: other
  href: https://artifacts.apis.io/sapling/eligibility/sapling-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sapling-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sapling/ai-preferences/sapling-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sapling-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sapling/data-license/sapling-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sapling-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://sapling.ai/.well-known/agent-skills/index.json
created: '2026-10-29'
description: Sapling provides a language model API toolkit and copilot for enterprise tasks, offering APIs and SDKs for grammar and spell checking, autocomplete, AI detection, paraphrasing, sentiment analysis, and more. The platform enables developers to integrate real‑time writing assistance and AI‑powered content generation into their applications, with customizable models, self‑hosting options, and extensive documentation for enterprise use cases.
finops:
- has_sources: true
  method: derived
  name: Sapling Finops
  primary_unit: ''
  service_category: ''
  slug: sapling-finops
  template: true
image: https://sapling.ai/static/img/sapling-logo-horizontal.png
jsonld:
- class_count: 1
  name: Sapling Context
  property_count: 1
  slug: sapling-context
layout: provider
modified: '2026-10-29'
name: Sapling
nav: Providers
network: true
overview: 'Sapling publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analysis API, Detection API, and 4 more. Tagged areas include Artificial Intelligence, Language-Model, Enterprise, and Productivity.


  The Sapling catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sapling''s developer surface includes authentication, changelog, documentation, API reference, support, engineering blog, pricing, and 39 more developer resources.'
plans:
- name: Sapling Plans Pricing
  plan_count: 1
  slug: sapling-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Sapling Rate Limits
  slug: sapling-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Sapling API Rules
  rule_count: 75
  severity_counts:
    error: 68
    hint: 0
    info: 1
    warn: 6
  slug: sapling-rules
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 17.9
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 64.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.88
  coverage:
    artifact_dirs: 45
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 35.6
    contract_quality: 62.7
    developer_ergonomics: 62.1
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/sapling/sapling-2026-11-03T142718.png
security:
- kind: authentication
  name: Sapling Authentication
  slug: sapling-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sapling Domain Security
  slug: sapling-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sapling Vulnerability Disclosure
  slug: sapling-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Sapling Trust Center
  slug: sapling-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
skill_count: 1
skills:
- name: autocomplete
  slug: sapling-autocomplete
  url: https://artifacts.apis.io/sapling/skills/sapling-autocomplete.md
slug: sapling
tags:
- Artificial Intelligence
- Language-Model
- Enterprise
- Productivity
website: https://sapling.ai/
---
