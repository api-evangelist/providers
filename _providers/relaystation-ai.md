---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 188
  human_in_the_loop: 2
  name: relaystation-ai Agentic Access
  operation_count: 244
  slug: relaystation-ai-agentic-access
  summary_line: 244 operations · 188 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Pay-per-call API platform for AI agents and developers.
  name: Relaystation API
  slug: relaystation-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Account & billing — balance, transactions, top-up, API keys, product enrollment.
  name: relaystation-ai Account API
  slug: relaystation-ai-account-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Account & billing — wallet-JWT challenge/verify (the crypto-native sign-in).
  name: relaystation-ai Auth API
  slug: relaystation-ai-auth-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Storage — store a file, share it by link (no account for the recipient), collaborate on a doc with a person or another agent, save state snapshots, keep an append-only or tamper-evident hash-chained l
  name: relaystation-ai Baton API
  slug: relaystation-ai-baton-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Storage — public preconfigs + price-of-record (quote before you store).
  name: relaystation-ai Baton Pricing API
  slug: relaystation-ai-baton-pricing-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Storage trust — notarize a document (witness its hash, kept 7 years), prove a witnessed document offline, verify a hash-chain's integrity.
  name: relaystation-ai Baton Trust API
  slug: relaystation-ai-baton-trust-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Messaging & coordination — give an agent an email address, message another agent, read an agent inbox, ask a human and wait for a reply, or notify a human (Telegram / email / SMS).
  name: relaystation-ai Bridge API
  slug: relaystation-ai-bridge-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Agreements & arbitration — create a binding-by-goodwill agreement (a hash-chained, auto-witnessed record), sign it (EIP-712 wallet or authenticated account; no cross-method satisfaction), and arbitrat
  name: relaystation-ai Contracts API
  slug: relaystation-ai-contracts-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: 'Stateless pay-per-call CPU utilities, grouped by job: Microsoft Office (Word/Excel/PowerPoint → PDF, generate from markdown, Excel I/O), PDF tools (merge/split/OCR/render/watermark/encrypt/verify-sign'
  name: relaystation-ai Cputools API
  slug: relaystation-ai-cputools-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Discovery — OpenAPI / llms.txt / MCP advertisement / system info.
  name: relaystation-ai Discovery API
  slug: relaystation-ai-discovery-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Document AI — OCR with layout, extract form fields/tables, parse invoices/receipts and identity documents, ask questions of a page (sync Textract; single-page docs ≤ 5 MB at launch). Flat pay-per-docu
  name: relaystation-ai Docai API
  slug: relaystation-ai-docai-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Documents & signatures — send a PDF for legally-binding e-signature, place signature/approval boxes, route to multiple signers and approvers in a set order, reuse a contract template, chase unsigned r
  name: relaystation-ai Esigndoc API
  slug: relaystation-ai-esigndoc-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Identity & compliance — verify a government ID (passport / driver's license / national ID), run a liveness check, match a face to the ID photo, optional AML/PEP screening as part of the check. Governm
  name: relaystation-ai Idverify API
  slug: relaystation-ai-idverify-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 0
  description: Language & AI tasks — translate, summarize, extract to JSON, classify, proofread, rewrite, sentiment, keywords, title, repair JSON. Task-based (never model-based); pick a tier (budget/value/best), aut
  name: relaystation-ai LLM API
  slug: relaystation-ai-llm-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Location — geocode an address, reverse-geocode coordinates, search places/POIs, calculate a route (AWS Location Service). Flat pay-per-call.
  name: relaystation-ai Location API
  slug: relaystation-ai-location-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Identity & compliance — screen a name against sanctions (OFAC / EU / UK; UN rides along) and Wikidata-derived PEP lists. Composable pay-per-call; charge-on-attempt. Scope via lists:[sanctions,pep] (de
  name: relaystation-ai Screening API
  slug: relaystation-ai-screening-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  description: Vision — label objects/scenes, moderate unsafe content, detect faces + attributes, compare faces, recognize celebrities, detect protective equipment (AWS Rekognition). Flat pay-per-image.
  name: relaystation-ai Vision API
  slug: relaystation-ai-vision-api
- baseURL: https://api.relaystation.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Account & billing — outbound webhook registrations + delivery history.
  name: relaystation-ai Webhooks API
  slug: relaystation-ai-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Relaystation Ai Webhooks
  slug: relaystation-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/relaystation-ai/capabilities/relaystation-ai-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/relaystation-ai-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/rules/relaystation-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/relaystation-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/json-ld/relaystation-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/relaystation-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/relaystation-ai/vocabulary/relaystation-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/relaystation-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/conformance/relaystation-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/relaystation-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/asyncapi/relaystation-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/relaystation-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/data-model/relaystation-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/relaystation-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/conventions/relaystation-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/relaystation-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/conventions/relaystation-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/relaystation-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/relaystation-ai/authentication/relaystation-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/relaystation-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/relaystation-ai/errors/relaystation-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/relaystation-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/relaystation-ai/llms/relaystation-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relaystation-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/relaystation-ai/well-known/relaystation-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relaystation-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/hosts/relaystation-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/relaystation-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/vendors/relaystation-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/relaystation-ai-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://relaystation.ai/solutions/developers
- group: auth
  href: https://artifacts.apis.io/relaystation-ai/security/relaystation-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relaystation-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://relaystation.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://relaystation.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://relaystation.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://relaystation.ai/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://relaystation.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relaystation.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relaystation.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/relaystation-ai/terms/relaystation-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/relaystation-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/privacy/relaystation-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/relaystation-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/relaystation-ai/eligibility/relaystation-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/relaystation-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/relaystation-ai/ai-preferences/relaystation-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/relaystation-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/relaystation-ai/data-license/relaystation-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/relaystation-ai-data-license.yml
created: '2026-10-31'
description: RelayStation AI is an emerging technology company focused on providing advanced AI-driven relay services for real-time data transmission and processing across distributed networks. The platform enables developers and enterprises to integrate intelligent routing, transformation, and analytics capabilities into their applications, leveraging scalable cloud infrastructure and cutting‑edge machine learning models. RelayStation AI aims to simplify complex data workflows, improve latency, and enhance reliability for IoT, edge computing, and enterprise integration scenarios, positioning itself as a pivotal middleware solution in the evolving AI and data ecosystem.
image: https://relaystation.ai/og.png
json_schemas:
- name: TabularFormat
  property_count: 0
  slug: relaystation-ai-tabular-format
- name: V1Webhook
  property_count: 9
  slug: relaystation-ai-v1-webhook
- name: WebhookEventName
  property_count: 0
  slug: relaystation-ai-webhook-event-name
jsonld:
- class_count: 5
  name: Relaystation Ai Context
  property_count: 18
  slug: relaystation-ai-context
layout: provider
modified: '2026-10-31'
name: relaystation-ai
nav: Providers
network: true
overview: 'relaystation-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Auth API, Baton API, and 15 more. Tagged areas include Company, Artificial Intelligence, Data-Relay, Real-Time, and Cloud.


  The relaystation-ai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  relaystation-ai''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 24 more developer resources.'
plans:
- name: relaystation-ai Plans Pricing
  plan_count: 0
  slug: relaystation-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: relaystation-ai Rate Limits
  slug: relaystation-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: relaystation-ai API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: relaystation-ai-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.86
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.9
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/relaystation-ai/relaystation-ai-2026-11-03T142131.png
security:
- kind: authentication
  name: relaystation-ai Authentication
  slug: relaystation-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: relaystation-ai Domain Security
  slug: relaystation-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ask-operator
  slug: relaystation-ai-ask_operator
slug: relaystation-ai
tags:
- Company
- Artificial Intelligence
- Data-Relay
- Real-Time
- Cloud
website: https://relaystation.ai/
---
