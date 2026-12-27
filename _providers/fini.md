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
    event_surface_described: false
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Fini Agentic Access
  operation_count: 56
  slug: fini-agentic-access
  summary_line: 56 operations · 38 acting
api_count: 1
apis:
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Agents API from Fini — 1 operation(s) for agents.
  name: Fini Agents API
  phrasing_intents:
  - id: listAgents
    intent: List the agents in my workspace
    question: Which AI agents are set up in my Fini workspace?
  phrasing_ops: 1
  slug: fini-agents-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Articles API from Fini — 6 operation(s) for articles.
  name: Fini Articles API
  phrasing_intents:
  - id: createArticle
    intent: Create a help center article
    question: How do I add a new help article to the knowledge base?
  - id: listArticles
    intent: List help center articles
    question: Which help articles are live in my knowledge base?
  - id: createArticleDraft
    intent: Create a draft from a live article
    question: Can I edit a live article by first making a draft of it?
  - id: deleteArticle
    intent: Delete a help center article
    question: How do I remove a help article from the knowledge base?
  - id: updateArticle
    intent: Update an existing help article
    question: How do I edit the text of an existing help article?
  - id: getArticlesByIds
    intent: Fetch articles by ID
    question: Can I fetch several help articles at once by their IDs?
  - id: moveArticle
    intent: Move a help article to another folder
    question: How do I move a help article into a different folder?
  - id: publishArticleDraft
    intent: Publish a draft article
    question: How do I publish a draft article so it goes live?
  phrasing_ops: 8
  slug: fini-articles-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Conversations API from Fini — 3 operation(s) for conversations.
  name: Fini Conversations API
  phrasing_intents:
  - id: bulkDeleteConversations
    intent: Delete up to 50 conversations at once
    question: Can I delete many conversations in a single request?
  - id: listConversations
    intent: List conversations in the workspace
    question: Which conversations happened in my workspace last week?
  - id: deleteConversation
    intent: Delete one conversation by ID
    question: How do I delete a single conversation through the public API?
  - id: getConversation
    intent: Fetch one conversation by ID
    question: How do I read the full transcript of one conversation?
  - id: generateAnswer
    intent: Send a message and get a public answer back
    question: How do I send a message to Fini and get the public events it creates back?
  phrasing_ops: 5
  slug: fini-conversations-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Knowledge API from Fini — 5 operation(s) for knowledge.
  name: Fini Knowledge API
  phrasing_intents:
  - id: bulkGenerateKnowledge
    intent: Queue knowledge generation for many sources
    question: Can I queue knowledge generation for several sources in a single request?
  - id: checkKnowledgeJobs
    intent: Check status of knowledge-generation jobs
    question: How do I check whether my background knowledge-generation jobs have finished?
  - id: generateKnowledge
    intent: Queue a knowledge-generation job from text
    question: How do I queue a knowledge-generation job from candidate text?
  - id: initializeKnowledgeFolders
    intent: Generate a knowledge tree template
    question: Can I get a downloadable template for importing a knowledge folder tree?
  - id: persistKnowledgeFolders
    intent: Import a knowledge folder tree into the graph
    question: How do I import a knowledge folder tree I built into the workspace?
  phrasing_ops: 5
  slug: fini-knowledge-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Knowledge Folders API from Fini — 4 operation(s) for knowledge folders.
  name: Fini Knowledge Folders API
  phrasing_intents:
  - id: createKnowledgeFolder
    intent: Create a folder in the knowledge tree
    question: How do I add a new folder to the knowledge tree?
  - id: getKnowledgeFolders
    intent: Get the knowledge tree snapshot
    question: What does the knowledge tree look like right now?
  - id: deleteKnowledgeFolder
    intent: Delete a folder from the knowledge tree
    question: How do I remove a folder from the knowledge tree?
  - id: updateKnowledgeFolder
    intent: Rename, redescribe or deactivate a knowledge folder
    question: How do I rename a folder in the knowledge tree?
  - id: moveKnowledgeFolder
    intent: Move a knowledge folder under a different parent
    question: How do I reorganize the knowledge tree by moving a folder?
  - id: assignKnowledgeToAgents
    intent: Assign or unassign knowledge folders to agents
    question: How do I make a knowledge folder available to an agent?
  phrasing_ops: 6
  slug: fini-knowledge-folders-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Prompts API from Fini — 3 operation(s) for prompts.
  name: Fini Prompts API
  phrasing_intents:
  - id: getPromptHistory
    intent: List an agent's prompt versions
    question: Which prompt versions have I saved for my agent?
  - id: getPrompts
    intent: Get the current merged prompts for an agent
    question: What prompts does my agent currently use?
  - id: updatePrompts
    intent: Save a new prompt version for an agent
    question: How do I save a new prompt version for my agent?
  phrasing_ops: 3
  slug: fini-prompts-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Rules API from Fini — 6 operation(s) for rules.
  name: Fini Rules API
  phrasing_intents:
  - id: createRule
    intent: Create a published help center rule
    question: How do I add a new published rule to the help center?
  - id: listRules
    intent: List published help center rules
    question: Which published help center rules exist in my workspace?
  - id: createRuleDraft
    intent: Generate a draft rule from instructions
    question: Can I generate a draft help center rule from instructions without publishing it?
  - id: deleteRule
    intent: Delete a help center rule
    question: How do I delete a help center rule?
  - id: getRule
    intent: Fetch a help center rule with its full tree
    question: How do I see the full tree of a published help center rule?
  - id: updateRule
    intent: Update an existing help center rule
    question: How do I edit an existing help center rule?
  - id: duplicateRule
    intent: Copy an existing help center rule
    question: How do I make a copy of an existing help center rule?
  - id: publishRuleDraft
    intent: Publish a draft rule to agents
    question: How do I publish a draft help center rule so agents can use it?
  phrasing_ops: 9
  slug: fini-rules-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Sources API from Fini — 5 operation(s) for sources.
  name: Fini Sources API
  phrasing_intents:
  - id: crawlLinks
    intent: Discover web links to ingest as sources
    question: How do I find more URLs to ingest from a seed link before importing them?
  - id: deleteSources
    intent: Delete knowledge sources and their articles
    question: How do I remove a source and its linked articles at once?
  - id: ingestSources
    intent: Queue web links or existing sources for ingestion
    question: How do I queue a web link for ingestion into knowledge sources?
  - id: listSources
    intent: List knowledge sources in the workspace
    question: Which web links and documents are in my knowledge sources?
  - id: getSource
    intent: Fetch one knowledge source
    question: What are the details of a single source?
  - id: refreshSources
    intent: Re-fetch existing sources for upstream changes
    question: How do I detect changes in sources I already imported?
  - id: listProviderResources
    intent: Discover importable resources from a connected provider
    question: What resources from my connected provider can I import?
  - id: registerProviderResources
    intent: Create or update sources from provider resources
    question: How do I create source records from resources in my connected provider?
  phrasing_ops: 8
  slug: fini-sources-api
- baseURL: https://api-prod.usefini.com/v2
  baseurl_source: declared
  description: The Tags API from Fini — 5 operation(s) for tags.
  name: Fini Tags API
  phrasing_intents:
  - id: createTag
    intent: Create a tag in a tag group
    question: How do I add a new tag to a tag group?
  - id: deleteTag
    intent: Delete a tag from a tag group
    question: Can I remove a tag from a tag group?
  - id: listTagsInGroup
    intent: List the tags in a tag group
    question: Which tags belong to a particular tag group?
  - id: updateTag
    intent: Update a tag in a tag group
    question: Can I rename a tag inside a tag group?
  - id: createTagGroup
    intent: Create a custom tag group
    question: How do I create a custom tag group?
  - id: listTagGroups
    intent: List tag groups
    question: What tag groups exist in my workspace?
  - id: deleteTagGroup
    intent: Delete a custom tag group
    question: Can I delete a custom tag group?
  - id: getTagGroup
    intent: Fetch a tag group
    question: What are the details of one tag group?
  phrasing_ops: 11
  slug: fini-tags-api
artifact_total: 29
collections:
- collection_type: open
  name: Fini AI Agents API
  slug: open-fini-agents-api
- collection_type: open
  name: Fini AI Agents Articles API
  slug: open-fini-articles-api
- collection_type: open
  name: Fini AI Agents Conversations API
  slug: open-fini-conversations-api
- collection_type: open
  name: Fini AI Agents Knowledge API
  slug: open-fini-knowledge-api
- collection_type: open
  name: Fini AI Agents Knowledge Folders API
  slug: open-fini-knowledge-folders-api
- collection_type: open
  name: Fini AI Agents Prompts API
  slug: open-fini-prompts-api
- collection_type: open
  name: Fini AI Agents Rules API
  slug: open-fini-rules-api
- collection_type: open
  name: Fini AI Agents Sources API
  slug: open-fini-sources-api
- collection_type: open
  name: Fini AI Agents Tags API
  slug: open-fini-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/fini/plans/fini-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fini-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/fini/capabilities/fini-capability-edges.yml
  title: Fini Business Capability Map
  type: CapabilityMap
  url: capabilities/fini-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://usefini.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.usefini.com/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usefini.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usefini.com/en/api-reference/authentication
- group: company
  title: ''
  type: Blog
  url: https://www.usefini.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.usefini.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.usefini.com/company/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usefini.com/security/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usefini.com/security/privacy-policy
- group: auth
  href: https://artifacts.apis.io/fini/authentication/fini-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fini-authentication.yml
- group: design
  href: https://artifacts.apis.io/fini/conventions/fini-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fini-conventions.yml
- group: design
  href: https://artifacts.apis.io/fini/errors/fini-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fini-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fini/lifecycle/fini-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fini-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fini/data-model/fini-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fini-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fini/mcp/fini-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fini-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fini/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/fini/overlays/fini-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fini-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fini/llms/fini-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fini-llms.txt
- group: agent
  href: https://artifacts.apis.io/fini/well-known/fini-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fini-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fini/agentic-access/fini-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fini-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fini/conformance/fini-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fini-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fini/security/fini-trust-center.yml
  title: ''
  type: Compliance
  url: security/fini-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fini/security/fini-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fini-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fini/security/fini-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fini-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fini/security/fini-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fini-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fini/security/fini-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fini-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/fini/terms/fini-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fini-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fini/privacy/fini-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fini-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fini/eligibility/fini-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fini-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fini/ai-preferences/fini-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fini-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fini/data-license/fini-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fini-data-license.yml
created: '2026-07-17'
description: Fini AI provides self-improving AI agents for enterprise customer support across voice, chat, and email. Built on a RAGless retrieval engine, the Fini Agent Loop, a self-updating Knowledge Atlas, and Agentic Actions, Fini understands customer intent, retrieves the right data, and takes action — resolving up to 90% of support tickets at 99% accuracy. It is purpose-built for regulated industries such as fintech, banking, healthcare, insurance, and e-commerce, with PII redaction, audit trails, and guardrails. Fini exposes a public v2 REST API for managing agents, conversations, knowledge (sources, articles, folders), rules, tags, and prompts, and for driving the agent loop through its Generate Answer endpoint. Backed by Y Combinator (S22) and Matrix Partners.
finops:
- has_sources: true
  method: derived
  name: Fini Finops
  primary_unit: resolved ticket
  service_category: ''
  slug: fini-finops
  template: false
image: https://mintcdn.com/fini/images/shared/logos/fini-light.png
layout: provider
modified: '2026-07-19'
name: Fini
nav: Providers
network: true
overview: 'Fini publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Articles API, Conversations API, and 6 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Service, and Customer Experience.


  The Fini catalog on APIs.io includes 1 Spectral governance ruleset.


  Fini''s developer surface includes documentation, API reference, engineering blog, pricing, signup flow, authentication, and 27 more developer resources.'
plans:
- name: Fini Plans Pricing
  plan_count: 3
  slug: fini-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Fini API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 2
  slug: fini-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.04
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 31.8
    contract_quality: 63.5
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/fini/fini-2026-07-25T214529.png
security:
- kind: authentication
  name: Fini Authentication
  slug: fini-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fini Domain Security
  slug: fini-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Fini Vulnerability Disclosure
  slug: fini-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Fini Trust Center
  slug: fini-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: Answer a customer question with a Fini agent
  slug: fini-answer-customer-question
  url: https://artifacts.apis.io/fini/skills/fini-answer-customer-question.md
- name: Export Fini conversations for QA and analytics
  slug: fini-export-conversations
  url: https://artifacts.apis.io/fini/skills/fini-export-conversations.md
- name: Ingest sources and publish knowledge to a Fini agent
  slug: fini-ingest-and-publish-knowledge
  url: https://artifacts.apis.io/fini/skills/fini-ingest-and-publish-knowledge.md
slug: fini
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Service
- Customer Experience
- Knowledge Management
- Conversational AI
- Voice AI
- Help Desk
- Regulated Industries
website: https://usefini.com
---
