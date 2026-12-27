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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: ActiveFence Agentic Access
  operation_count: 18
  slug: activefence-agentic-access
  summary_line: 18 operations · 16 acting
api_count: 2
apis:
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Provides APIs to manage API key(s), including adding new keys, listing existing keys, and deleting keys.
  name: ActiveFence api keys API
  phrasing_intents:
  - id: post-generate-api-key
    intent: Generate a new API key
    question: How do I create a new API key for my application?
  - id: get-api-keys
    intent: List my API keys
    question: Which API keys have I generated?
  - id: delete-api-key
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: activefence-api-keys-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Collection API Represents grouped entities. A collection is comprised of multiple items grouped together in a playlist, album, folder, group or channel on your platform. For example, a playlist of vid
  name: ActiveFence Collection API
  phrasing_intents:
  - id: post-collections
    intent: Send a collection for content analysis
    question: How do I send a playlist or folder to Alice for violation detection?
  phrasing_ops: 1
  slug: activefence-collection-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Content APIs Represents WHAT content was created on your platform, such as a post, comment, review, message, article or data. For example, a web page containing a video, a customer review of a product
  name: ActiveFence Content API
  phrasing_intents:
  - id: post-content-text
    intent: Submit text for content safety analysis (asynchronous)
    question: How do I send a long text post to Alice for content safety review?
  - id: post-sync-content-text
    intent: Analyze text synchronously
    question: Can I get a content safety verdict on text right away instead of waiting for a callback?
  - id: post-sync-content-bulk-text
    intent: Analyze many text items in one synchronous request
    question: Is there a way to send a batch of text items for review in a single synchronous call?
  - id: post-sync-content-image
    intent: Analyze an image synchronously
    question: Can I get a content safety verdict on an image right away?
  - id: post-content-image
    intent: Submit an image for content risk analysis
    question: How do I send an image to Alice for copyright and policy violation analysis?
  - id: post-content-video
    intent: Submit a video for content risk analysis
    question: How do I send a video so Alice can flag policy violations?
  - id: post-content-audio
    intent: Submit an audio file for content risk analysis
    question: How do I send an audio file for content policy review?
  phrasing_ops: 7
  slug: activefence-content-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: The Flags API enables you to send details about the flag made on an item on your platform to the Alice T&S platform.
  name: ActiveFence Flags API
  phrasing_intents:
  - id: post-flags
    intent: Report a flagged item to Alice
    question: How do I report offensive content, a user or a collection to Alice?
  phrasing_ops: 1
  slug: activefence-flags-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Users API Represents WHO created content on your platform. These are the end users that have uploaded content to your platform, meaning the people who are the creators or publishers of the content. Fo
  name: ActiveFence Users API
  phrasing_intents:
  - id: post-users-upsert
    intent: Send user details for T&S violation analysis
    question: How do I send a user's name, description and nickname to Alice for T&S violation analysis?
  phrasing_ops: 1
  slug: activefence-users-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: WonderBuild provides red teaming and security assessment tools for AI applications. APIs for running comprehensive security assessments on gen-AI applications.
  name: ActiveFence Wonder Build API
  phrasing_intents:
  - id: get-assessments
    intent: List red teaming assessments
    question: Which red teaming assessments have been run against my AI apps?
  - id: run-assessment
    intent: Run an existing red teaming assessment
    question: How do I run a red teaming assessment that is already defined?
  - id: clone-and-run-assessment
    intent: Clone and run an assessment
    question: Can I clone an assessment and run the clone with different prompts?
  - id: run-assessment-preset
    intent: Run an assessment from a preset
    question: How do I run a red teaming assessment from a preset for a specific app version?
  phrasing_ops: 4
  slug: activefence-wonderbuild-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: 'WonderFence provides real-time guardrails for AI-generated content. APIs for evaluating and moderating AI-generated content and interactions to protect against harmful outputs and prompt attacks. ## A'
  name: ActiveFence Wonder Fence API
  phrasing_intents:
  - id: post-genai-evaluate
    intent: Evaluate a message against guardrails
    question: How do I check whether a message violates my content guardrails?
  phrasing_ops: 1
  slug: activefence-wonderfence-api
artifact_total: 22
asyncapis:
- description: ''
  name: Activefence Webhooks
  slug: activefence-webhooks
collections:
- collection_type: open
  name: Alice API Documentation api keys API
  slug: open-activefence-api-keys-api
- collection_type: open
  name: Alice API Documentation Collection API
  slug: open-activefence-collection-api
- collection_type: open
  name: Alice API Documentation Content API
  slug: open-activefence-content-api
- collection_type: open
  name: Alice API Documentation Flags API
  slug: open-activefence-flags-api
- collection_type: open
  name: Alice API Documentation Users API
  slug: open-activefence-users-api
- collection_type: open
  name: Alice API Documentation Wonder Build API
  slug: open-activefence-wonderbuild-api
- collection_type: open
  name: Alice API Documentation Wonder Fence API
  slug: open-activefence-wonderfence-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://alice.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/activefence/capabilities/activefence-capability-edges.yml
  title: ActiveFence Business Capability Map
  type: CapabilityMap
  url: capabilities/activefence-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/activefence/mcp/activefence-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/activefence-mcp.yml
- group: agent
  href: https://artifacts.apis.io/activefence/agentic-access/activefence-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/activefence-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://alice.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.activefence.com/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.activefence.com/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs.activefence.com/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.activefence.com/index.html#section/Authentication
- group: operate
  title: ''
  type: Support
  url: https://alice.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://alice.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ActiveFence
- group: start
  title: ''
  type: Login
  url: https://app.alice.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alice.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alice.io/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/activefence-demo-team
- group: agent
  href: https://artifacts.apis.io/activefence/llms/activefence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/activefence-llms.txt
- group: build
  href: https://artifacts.apis.io/activefence/packages/activefence-packages.yml
  title: ''
  type: Packages
  url: packages/activefence-packages.yml
- group: build
  href: https://artifacts.apis.io/activefence/packages/activefence-packages.yml
  title: ''
  type: SDKs
  url: packages/activefence-packages.yml
- group: build
  href: https://artifacts.apis.io/activefence/cli/activefence-cli.yml
  title: ''
  type: CLI
  url: cli/activefence-cli.yml
- group: auth
  href: https://artifacts.apis.io/activefence/authentication/activefence-authentication.yml
  title: ''
  type: Authentication
  url: authentication/activefence-authentication.yml
- group: design
  href: https://artifacts.apis.io/activefence/conventions/activefence-conventions.yml
  title: ''
  type: Conventions
  url: conventions/activefence-conventions.yml
- group: design
  href: https://artifacts.apis.io/activefence/errors/activefence-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/activefence-problem-types.yml
- group: design
  href: https://artifacts.apis.io/activefence/lifecycle/activefence-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/activefence-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/activefence/conformance/activefence-conformance.yml
  title: ''
  type: Conformance
  url: conformance/activefence-conformance.yml
- group: auth
  href: https://artifacts.apis.io/activefence/conformance/activefence-conformance.yml
  title: ''
  type: Compliance
  url: conformance/activefence-conformance.yml
- group: auth
  href: https://artifacts.apis.io/activefence/security/activefence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/activefence-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/activefence/well-known/activefence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/activefence-well-known.yml
- group: design
  href: https://artifacts.apis.io/activefence/asyncapi/activefence-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/activefence-webhooks.yml
- group: design
  href: https://artifacts.apis.io/activefence/data-model/activefence-data-model.yml
  title: ''
  type: DataModel
  url: data-model/activefence-data-model.yml
- group: agent
  href: https://artifacts.apis.io/activefence/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/activefence/overlays/activefence-alice-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/activefence-alice-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/activefence/terms/activefence-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/activefence-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/activefence/privacy/activefence-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/activefence-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/activefence/eligibility/activefence-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/activefence-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/activefence/ai-preferences/activefence-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/activefence-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/activefence/data-license/activefence-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/activefence-data-license.yml
created: '2026-08-06'
description: 'ActiveFence — now operating as Alice — is an AI security, safety and trust & safety company headquartered in New York and Tel Aviv. It sells two product families through one REST API at api.alice.io: ActiveFamily (ActiveScore automated detection plus the ActiveOS moderation workbench) for user-generated-content trust and safety across text, image, video and audio in 120+ languages and 20+ abuse areas; and WonderSuite for generative-AI protection — WonderBuild (pre-deployment red teaming and adversarial assessment of models, apps and agents), WonderFence (real-time runtime guardrails that evaluate prompts and responses for prompt injection, jailbreaks, PII leakage and policy violations) and WonderCheck (ongoing post-launch evaluation and drift detection). The API offers synchronous endpoints for low-latency moderation and asynchronous endpoints that acknowledge receipt and post results back to a customer-configured callback URL, plus configurable action webhooks fired from the
  ActiveOS moderation view or an automated workflow. Authentication is a single af-api-key header issued from the platform console; the default rate limit is 50 requests per second. First-party SDKs ship for Python (wonderfence-sdk) and TypeScript (@alice-io/wonderfence-ts-sdk), with a Parlant integration and the open-source Caterpillar agent-skill security scanner. Alice is SOC 2 and ISO 27001 certified.'
image: https://cdn.prod.website-files.com/69005ca0f0832195cbc1370c/6966208e49b12596bab0f42e_Group%201707480796.png
layout: provider
modified: '2026-10-06'
name: ActiveFence
nav: Providers
network: true
overview: 'ActiveFence publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including api keys API, Collection API, Content API, and 4 more. Tagged areas include AI Safety, AI Security, Trust and Safety, Content Moderation, and Guardrails.


  The ActiveFence catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ActiveFence''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, CLI, authentication, and 30 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: ActiveFence API Rules
  rule_count: 75
  severity_counts:
    error: 69
    hint: 0
    info: 2
    warn: 4
  slug: activefence-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.87
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 70.3
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/activefence/activefence-2026-08-07T160856.png
security:
- kind: authentication
  name: ActiveFence Authentication
  slug: activefence-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ActiveFence Domain Security
  slug: activefence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Guard GenAI prompts and responses with WonderFence
  slug: activefence-guard-genai-messages
  url: https://artifacts.apis.io/activefence/skills/activefence-guard-genai-messages.md
- name: Moderate user-generated content with ActiveScore
  slug: activefence-moderate-user-content
  url: https://artifacts.apis.io/activefence/skills/activefence-moderate-user-content.md
- name: Run a WonderBuild red-team assessment
  slug: activefence-run-redteam-assessment
  url: https://artifacts.apis.io/activefence/skills/activefence-run-redteam-assessment.md
slug: activefence
tags:
- AI Safety
- AI Security
- Trust and Safety
- Content Moderation
- Guardrails
- Red Teaming
- LLM Security
- Prompt Injection
- AI Governance
- Risk Scoring
- User Generated Content
- Child Safety
website: https://alice.io/
---
