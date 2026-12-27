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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Unblocked Agentic Access
  operation_count: 12
  slug: unblocked-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://getunblocked.com/api/v1
  baseurl_source: declared
  description: Ask Unblocked questions and retrieve answers asynchronously. Submit a question using the PUT endpoint and poll for the response using the GET endpoint.
  name: Unblocked Answers API
  phrasing_intents:
  - id: listAnswers
    intent: List my organization's questions and answers
    question: Which questions have been asked in my organization and what were the answers?
  - id: deleteAnswer
    intent: Delete a question and its answer
    question: Can I permanently delete a question and its answer?
  - id: getAnswer
    intent: Poll a pending question for its answer
    question: Has my question been answered yet?
  - id: askQuestion
    intent: Ask a question and get an answer
    question: How do I ask a question and get an answer back?
  phrasing_ops: 4
  slug: unblocked-answers-api
- baseURL: https://getunblocked.com/api/v1
  baseurl_source: declared
  description: A collection in Unblocked allows you to organize related documents from various data sources, such as customer support tools, knowledge bases, and internal wikis, which are not natively supported by U
  name: Unblocked Collections API
  phrasing_intents:
  - id: listCollections
    intent: List my data collections
    question: Which data collections have I created?
  - id: createCollection
    intent: Create a data collection
    question: How do I group my documents into a collection?
  - id: deleteCollection
    intent: Delete a data collection
    question: Does deleting a collection also remove its documents?
  - id: getCollection
    intent: Get a data collection
    question: What is the name and description of one collection?
  - id: saveCollection
    intent: Update a data collection
    question: Can I rename or redescribe an existing collection?
  phrasing_ops: 5
  slug: unblocked-collections-api
- baseURL: https://getunblocked.com/api/v1
  baseurl_source: declared
  description: A document contains content that Unblocked uses to answer questions. Each document is associated with a collection, so you must create a collection before adding documents. Documents used to provide a
  name: Unblocked Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents in a collection
    question: Which documents have been added to my collection?
  - id: putDocument
    intent: Add or update a document
    question: How do I add a new document to a collection?
  - id: deleteDocument
    intent: Delete a document
    question: How do I remove a document from a collection?
  phrasing_ops: 3
  slug: unblocked-documents-api
artifact_total: 17
collections:
- collection_type: open
  name: Unblocked Public API Reference Answers API
  slug: open-unblocked-answers-api
- collection_type: open
  name: Unblocked Public API Reference Answers Collections API
  slug: open-unblocked-collections-api
- collection_type: open
  name: Unblocked Public API Reference Answers Documents API
  slug: open-unblocked-documents-api
common:
- group: other
  href: https://artifacts.apis.io/unblocked/capabilities/unblocked-capability-edges.yml
  title: Unblocked Business Capability Map
  type: CapabilityMap
  url: capabilities/unblocked-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/unblocked/plans/unblocked-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unblocked-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://getunblocked.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/unblocked/overlays/unblocked-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unblocked-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://getunblocked.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getunblocked.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getunblocked.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getunblocked.com/api-reference/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getunblocked.com/api-reference/quickstart
- group: company
  title: ''
  type: Blog
  url: https://getunblocked.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unblocked
- group: commercial
  title: ''
  type: Pricing
  url: https://getunblocked.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://getunblocked.com/dashboard/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getunblocked.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getunblocked.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getunblocked.com
- group: operate
  href: https://artifacts.apis.io/unblocked/changelog/unblocked-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unblocked-changelog.yml
- group: agent
  href: https://artifacts.apis.io/unblocked/llms/unblocked-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unblocked-llms.txt
- group: agent
  href: https://artifacts.apis.io/unblocked/mcp/unblocked-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unblocked-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unblocked/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/unblocked/cli/unblocked-cli.yml
  title: ''
  type: CLI
  url: cli/unblocked-cli.yml
- group: build
  href: https://artifacts.apis.io/unblocked/packages/unblocked-packages.yml
  title: ''
  type: Packages
  url: packages/unblocked-packages.yml
- group: build
  href: https://artifacts.apis.io/unblocked/packages/unblocked-packages.yml
  title: ''
  type: SDKs
  url: packages/unblocked-packages.yml
- group: agent
  href: https://artifacts.apis.io/unblocked/well-known/unblocked-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unblocked-well-known.yml
- group: auth
  href: https://artifacts.apis.io/unblocked/authentication/unblocked-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unblocked-authentication.yml
- group: design
  href: https://artifacts.apis.io/unblocked/conventions/unblocked-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unblocked-conventions.yml
- group: design
  href: https://artifacts.apis.io/unblocked/conventions/unblocked-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unblocked-conventions.yml
- group: design
  href: https://artifacts.apis.io/unblocked/errors/unblocked-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unblocked-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unblocked/lifecycle/unblocked-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unblocked-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unblocked/conformance/unblocked-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unblocked-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getunblocked.com/
- group: auth
  href: https://artifacts.apis.io/unblocked/security/unblocked-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unblocked-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unblocked/security/unblocked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unblocked-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/unblocked/agentic-access/unblocked-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unblocked-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unblocked/data-model/unblocked-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unblocked-data-model.yml
- group: operate
  title: ''
  type: Support
  url: https://getunblocked.com/dashboard?showIntercom=true
- group: commercial
  href: https://artifacts.apis.io/unblocked/terms/unblocked-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unblocked-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unblocked/privacy/unblocked-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unblocked-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unblocked/eligibility/unblocked-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unblocked-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unblocked/ai-preferences/unblocked-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unblocked-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unblocked/data-license/unblocked-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unblocked-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unblocked/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/unblocked/repo-rules-agent
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://getunblocked.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Unblocked is an AI context engine for engineering teams that consolidates code, documentation, tickets, and conversations from sources like GitHub, Slack, Jira, Confluence, Notion, and Google Drive into grounded, cited answers for engineers and AI coding agents. The product spans developer Q&A, AI code review with risk assessment, a CI failure agent, an official MCP server (local via the Unblocked CLI and hosted remote), open-source Agent Skills, and a Public API for ingesting custom documents and asking questions programmatically. Built by Next Chapter Software Inc and backed by Amplify Partners.
finops:
- has_sources: true
  method: derived
  name: Unblocked Finops
  primary_unit: user
  service_category: ''
  slug: unblocked-finops
  template: false
image: https://avatars.githubusercontent.com/u/91906527?s=300
layout: provider
mcp_servers:
- description: Unblocked ships an official MCP server. On macOS it is built and run by the Unblocked CLI (`unblocked mcp`, JSON-RPC over stdio), installed one-shot via `curl -fsSL https://getunblocked.com/install-mc
  name: Unblocked MCP Server
  slug: unblocked
modified: '2026-10-06'
name: Unblocked
nav: Providers
network: true
overview: 'Unblocked publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Answers API, Collections API, and Documents API. Tagged areas include Company, Developer Tools, Artificial Intelligence, Developer Experience, and Knowledge Management.


  The Unblocked catalog on APIs.io includes 1 Spectral governance ruleset.


  Unblocked''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 37 more developer resources.'
plans:
- name: Unblocked Plans Pricing
  plan_count: 2
  slug: unblocked-plans-pricing
- name: Unblocked Price Estimates
  plan_count: 0
  slug: unblocked-price-estimates
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Unblocked API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: unblocked-rules
score:
  band: strong
  composite: 65.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 63.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.01
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 62.4
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 65.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/unblocked/unblocked-2026-08-17T082549.png
security:
- kind: authentication
  name: Unblocked Authentication
  slug: unblocked-authentication
  summary_line: http-bearer/oauth2 · 2 schemes
- kind: domain-security
  name: Unblocked Domain Security
  slug: unblocked-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Unblocked Trust Center
  slug: unblocked-trust-center
  summary_line: SOC 2 Type II, SOC 3, CASA Tier 2, GDPR
skill_count: 2
skills:
- name: Ask Unblocked a question and poll for the answer
  slug: unblocked-ask-and-poll-answer
  url: https://artifacts.apis.io/unblocked/skills/unblocked-ask-and-poll-answer.md
- name: Ingest custom documents into Unblocked
  slug: unblocked-ingest-custom-docs
  url: https://artifacts.apis.io/unblocked/skills/unblocked-ingest-custom-docs.md
slug: unblocked
tags:
- Company
- Developer Tools
- Artificial Intelligence
- Developer Experience
- Knowledge Management
- Code Review
- MCP
- AI Agents
- Context Engineering
- Search
website: https://getunblocked.com
---
