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
    cli: na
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Alice Agentic Access
  operation_count: 18
  slug: alice-agentic-access
  summary_line: 18 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Provides APIs to manage API key(s), including adding new keys, listing existing keys, and deleting keys.
  name: Alice api keys API
  slug: alice-api-keys-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Collection API Represents grouped entities. A collection is comprised of multiple items grouped together in a playlist, album, folder, group or channel on your platform. For example, a playlist of vid
  name: Alice Collection API
  slug: alice-collection-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Content APIs Represents WHAT content was created on your platform, such as a post, comment, review, message, article or data. For example, a web page containing a video, a customer review of a product
  name: Alice Content API
  slug: alice-content-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: The Flags API enables you to send details about the flag made on an item on your platform to the Alice T&S platform.
  name: Alice Flags API
  slug: alice-flags-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: Users API Represents WHO created content on your platform. These are the end users that have uploaded content to your platform, meaning the people who are the creators or publishers of the content. Fo
  name: Alice Users API
  slug: alice-users-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: WonderBuild provides red teaming and security assessment tools for AI applications. APIs for running comprehensive security assessments on gen-AI applications.
  name: Alice WonderBuild API
  slug: alice-wonderbuild-api
- baseURL: https://api.alice.io
  baseurl_source: declared
  description: 'WonderFence provides real-time guardrails for AI-generated content. APIs for evaluating and moderating AI-generated content and interactions to protect against harmful outputs and prompt attacks. ## A'
  name: Alice WonderFence API
  slug: alice-wonderfence-api
artifact_total: 22
asyncapis:
- description: ''
  name: Alice Webhooks
  slug: alice-webhooks
collections:
- collection_type: open
  name: Alice API Documentation api keys API
  slug: open-alice-api-keys-api
- collection_type: open
  name: Alice API Documentation collection API
  slug: open-alice-collection-api
- collection_type: open
  name: Alice API Documentation content API
  slug: open-alice-content-api
- collection_type: open
  name: Alice API Documentation flags API
  slug: open-alice-flags-api
- collection_type: open
  name: Alice API Documentation users API
  slug: open-alice-users-api
- collection_type: open
  name: Alice API Documentation WonderBuild API
  slug: open-alice-wonderbuild-api
- collection_type: open
  name: Alice API Documentation WonderFence API
  slug: open-alice-wonderfence-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://alice.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/alice/overlays/alice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alice-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alice.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alice.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alice.io/reference
- group: company
  title: ''
  type: Blog
  url: https://alice.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alice.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alice.io/privacy-policy
- group: agent
  href: https://artifacts.apis.io/alice/llms/alice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alice-llms.txt
- group: auth
  href: https://artifacts.apis.io/alice/authentication/alice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alice-authentication.yml
- group: agent
  href: https://artifacts.apis.io/alice/agentic-access/alice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alice/security/alice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alice-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alice/mcp/alice-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alice-mcp.yml
- group: design
  href: https://artifacts.apis.io/alice/asyncapi/alice-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alice-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alice/errors/alice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alice/conventions/alice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alice-conventions.yml
- group: design
  href: https://artifacts.apis.io/alice/lifecycle/alice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alice/data-model/alice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alice-data-model.yml
- group: design
  href: https://artifacts.apis.io/alice/conformance/alice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alice-conformance.yml
- group: auth
  href: https://artifacts.apis.io/alice/conformance/alice-conformance.yml
  title: ''
  type: Compliance
  url: conformance/alice-conformance.yml
- group: build
  href: https://artifacts.apis.io/alice/packages/alice-packages.yml
  title: ''
  type: Packages
  url: packages/alice-packages.yml
- group: agent
  href: https://artifacts.apis.io/alice/well-known/alice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alice-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://alice.io/
- group: commercial
  href: https://artifacts.apis.io/alice/terms/alice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alice/privacy/alice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alice/eligibility/alice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alice/ai-preferences/alice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alice-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alice/data-license/alice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alice-data-license.yml
created: '2026-07-17'
description: Alice (formerly ActiveFence) is an enterprise AI security, safety, and trust platform for the GenAI era. Its WonderSuite platform stress-tests, guards, and monitors AI models, applications, and agents against jailbreaks, prompt injection, unsafe outputs, and policy violations. The Alice API provides content analysis (text, image, video, and audio moderation), real-time GenAI message evaluation (WonderFence), and adversarial red-team assessments (WonderBuild), authenticated with an af-api-key header and delivering asynchronous results via callback webhooks. Alice safeguards more than 3 billion users across 120+ languages and is SOC 2 and ISO 27001 certified.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alice.png
layout: provider
modified: '2026-10-06'
name: Alice
nav: Providers
network: true
overview: 'Alice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including api keys API, Collection API, Content API, and 4 more. Tagged areas include Company, Developer Tools, AI Security, AI Safety, and Content Moderation.


  The Alice catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Alice''s developer surface includes documentation, API reference, engineering blog, authentication, and 25 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Alice API Rules
  rule_count: 75
  severity_counts:
    error: 69
    hint: 0
    info: 2
    warn: 4
  slug: alice-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 43.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.66
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 46.7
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/alice/alice-2026-07-25T195611.png
security:
- kind: authentication
  name: Alice Authentication
  slug: alice-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Alice Domain Security
  slug: alice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Evaluate a GenAI message with Alice WonderFence
  slug: alice-evaluate-genai-message
  url: https://artifacts.apis.io/alice/skills/alice-evaluate-genai-message.md
- name: Moderate content with Alice
  slug: alice-moderate-content
  url: https://artifacts.apis.io/alice/skills/alice-moderate-content.md
- name: Run an Alice red-team assessment
  slug: alice-run-redteam-assessment
  url: https://artifacts.apis.io/alice/skills/alice-run-redteam-assessment.md
slug: alice
tags:
- Company
- Developer Tools
- AI Security
- AI Safety
- Content Moderation
- Trust and Safety
- LLM Guardrails
- Red Teaming
- Generative AI
website: https://alice.io/
---
