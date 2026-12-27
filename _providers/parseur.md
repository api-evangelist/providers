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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: Parseur Agentic Access
  operation_count: 29
  slug: parseur-agentic-access
  summary_line: 29 operations · 19 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.parseur.com
  baseurl_source: declared
  description: The async API from Parseur — 7 operation(s) for async.
  name: Parseur Async API
  phrasing_intents:
  - id: postParserByIdUpload
    intent: Upload a binary document to a parser
    question: How do I send a scanned invoice to a parser for extraction?
  - id: postEmail
    intent: Upload an email or text document
    question: Can I parse an email by its subject and sender instead of uploading a file?
  - id: postDocumentByIdProcess
    intent: Reprocess a parsed document
    question: Can I re-run the parsing on a document that already went through?
  - id: postDocumentByIdCopyByTargetMailboxId
    intent: Copy a document to another mailbox
    question: Can I copy a parsed document into another mailbox?
  - id: deleteParserById
    intent: Delete a parser
    question: How do I delete a parser I no longer use?
  - id: postParserByIdCopy
    intent: Copy a parser
    question: Can I duplicate a parser into another mailbox?
  - id: postTemplateByIdCopyByTargetMailboxId
    intent: Copy a template to another mailbox
    question: Can I copy a template into a different mailbox?
  phrasing_ops: 7
  slug: parseur-async-api
- baseURL: https://api.parseur.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Bootstrap API from Parseur — 1 operation(s) for bootstrap.
  name: Parseur Bootstrap API
  phrasing_intents:
  - id: getBootstrap
    intent: Get the bootstrap configuration
    question: What bootstrap config does Parseur use?
  phrasing_ops: 1
  slug: parseur-bootstrap-api
- baseURL: https://api.parseur.com
  baseurl_source: declared
  description: The Document API from Parseur — 3 operation(s) for document.
  name: Parseur Document API
  phrasing_intents:
  - id: getDocumentById
    intent: Get a document
    question: How do I fetch the full record of one document?
  - id: deleteDocumentById
    intent: Delete a document
    question: How do I delete a document I no longer need?
  - id: getDocumentByIdLogSet
    intent: List a document's logs
    question: What processing logs exist for a document?
  - id: postDocumentByIdSkip
    intent: Skip a document
    question: How do I skip a document I don't want to process?
  phrasing_ops: 4
  slug: parseur-document-api
- baseURL: https://api.parseur.com
  baseurl_source: declared
  description: The Parser API from Parseur — 8 operation(s) for parser.
  name: Parseur Parser API
  phrasing_intents:
  - id: getParserByIdDocumentSet
    intent: List documents in a mailbox
    question: Which documents have arrived in a mailbox?
  - id: getParser
    intent: List mailboxes
    question: What mailboxes do I have?
  - id: postParser
    intent: Create a mailbox
    question: How do I set up a new mailbox to parse incoming documents?
  - id: getParserById
    intent: Get a mailbox
    question: What are the settings of one mailbox?
  - id: putParserById
    intent: Update a mailbox
    question: How do I change the settings of an existing mailbox?
  - id: getParserByIdSchema
    intent: Get a mailbox's field schema
    question: What fields does a mailbox extract from documents?
  - id: getParserByIdExportConfig
    intent: List custom downloads for a mailbox
    question: What custom downloads are configured for a mailbox?
  - id: postParserByIdExportConfig
    intent: Create a custom download for a mailbox
    question: How do I add a new custom CSV or Excel download to a mailbox?
  phrasing_ops: 13
  slug: parseur-parser-api
- baseURL: https://api.parseur.com
  baseurl_source: declared
  description: The Template API from Parseur — 1 operation(s) for template.
  name: Parseur Template API
  phrasing_intents:
  - id: getTemplateById
    intent: Get a template
    question: How do I look up one template by id?
  - id: deleteTemplateById
    intent: Delete a template
    question: How do I delete a template?
  phrasing_ops: 2
  slug: parseur-template-api
- baseURL: https://api.parseur.com
  baseurl_source: declared
  description: The Webhook API from Parseur — 2 operation(s) for webhook.
  name: Parseur Webhook API
  phrasing_intents:
  - id: postWebhook
    intent: Create a webhook
    question: How do I send a webhook to a URL when a document is processed?
  - id: deleteWebhookById
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 2
  slug: parseur-webhook-api
artifact_total: 21
collections:
- collection_type: open
  name: Parseur async API
  slug: open-parseur-async-api
- collection_type: open
  name: Parseur async Bootstrap API
  slug: open-parseur-bootstrap-api
- collection_type: open
  name: Parseur async Document API
  slug: open-parseur-document-api
- collection_type: open
  name: Parseur async Parser API
  slug: open-parseur-parser-api
- collection_type: open
  name: Parseur async Template API
  slug: open-parseur-template-api
- collection_type: open
  name: Parseur async Webhook API
  slug: open-parseur-webhook-api
- collection_type: open
  name: Parseur
  slug: open-parseur
common:
- group: commercial
  href: https://artifacts.apis.io/parseur/plans/parseur-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parseur-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/parseur/agentic-access/parseur-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parseur-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parseur/security/parseur-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parseur-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parseur/security/parseur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parseur-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parseur/authentication/parseur-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parseur-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://parseur.com
- group: start
  title: ''
  type: Portal
  url: https://app.parseur.com
- group: start
  title: ''
  type: Signup
  url: https://app.parseur.com/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://app.parseur.com/accounts/login/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.parseur.com/
- group: operate
  title: ''
  type: SupportCenter
  url: https://help.parseur.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.parseur.com/openapi.json
- group: auth
  title: ''
  type: APIKeys
  url: https://app.parseur.com/account/api-keys
- group: company
  title: ''
  type: About
  url: https://parseur.com/about
- group: company
  title: ''
  type: Blog
  url: https://parseur.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://parseur.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://parseur.com/integrations
- group: operate
  title: ''
  type: Contact
  url: https://parseur.com/contact
- group: company
  title: ''
  type: Careers
  url: https://parseur.com/jobs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parseur.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parseur.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://help.parseur.com/en/articles/4578268-security-and-privacy-at-parseur
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parseur.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/parseur
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/parseur
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parseur.com
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@parseur
- group: other
  title: ''
  type: Reddit
  url: https://www.reddit.com/r/Parseur/
- group: commercial
  title: ''
  type: Plans
  url: https://parseur.com/pricing
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.parseur.com/
- group: commercial
  href: https://artifacts.apis.io/parseur/terms/parseur-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parseur-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/parseur/privacy/parseur-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/parseur-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/parseur/eligibility/parseur-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/parseur-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/parseur/ai-preferences/parseur-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/parseur-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/parseur/data-license/parseur-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parseur-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://parseur.com/.well-known/agent-skills/index.json
created: '2026-05-25'
description: Parseur is an AI-powered document and email parsing platform headquartered in Singapore that automatically extracts structured data from PDFs, emails, scanned documents, and arbitrary file uploads, then routes the resulting JSON, CSV, or Excel records into downstream systems via webhooks, native integrations, or its REST API. The platform combines Vision AI, Text AI, template-based extraction, OCR, normalization, and field validation behind a forwarding email address per mailbox, and connects to more than 1,000 applications including Zapier, Make, n8n, Power Automate, Google Sheets, Airtable, Salesforce, Excel, and Slack. Parseur exposes a public REST API at https://api.parseur.com with an OpenAPI 3.1 specification covering mailbox (parser) management, document upload and lifecycle, templates, custom export configurations, and webhook subscriptions, secured with a per-account Token-based Authorization header. Pricing is volume-based on pages processed, with a permanent free
  tier (20 pages/month) and Base, Scale, and Enterprise tiers that scale up to 10 million pages per month.
finops:
- has_sources: true
  method: derived
  name: Parseur Finops
  primary_unit: page
  service_category: ''
  slug: parseur-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parseur.png
layout: provider
modified: '2026-05-25'
name: Parseur
nav: Providers
network: true
overview: 'Parseur publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Async API, Bootstrap API, Document API, and 3 more. Tagged areas include Artificial Intelligence, Document Parsing, Document Processing, Document Extraction, and Email Parsing.


  The Parseur catalog on APIs.io includes 1 Spectral governance ruleset.


  Parseur''s developer surface includes authentication, developer portal, signup flow, documentation, engineering blog, pricing, GitHub presence, and 29 more developer resources.'
plans:
- name: Parseur Plans Pricing
  plan_count: 18
  slug: parseur-plans-pricing
- name: Parseur Price Estimates
  plan_count: 0
  slug: parseur-price-estimates
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Parseur API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 6
  slug: parseur-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.51
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 13.6
    contract_quality: 58.7
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parseur/parseur-2026-06-20T191421.png
security:
- kind: authentication
  name: Parseur Authentication
  slug: parseur-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Parseur Domain Security
  slug: parseur-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Parseur Vulnerability Disclosure
  slug: parseur-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: parseur
tags:
- Artificial Intelligence
- Document Parsing
- Document Processing
- Document Extraction
- Email Parsing
- OCR
- Data Extraction
- Vision AI
- Automation
- Webhook
- Mailboxes
- Software-as-a-Service
website: https://parseur.com
---
