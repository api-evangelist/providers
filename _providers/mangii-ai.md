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
  band: agent-native
  dimensions:
    agent_card: flavored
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Mangii Agentic Access
  operation_count: 16
  slug: mangii-ai-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.mangii.ai
  baseurl_source: declared
  description: The billing API from Mangii — 4 operation(s) for billing.
  name: Mangii Billing API
  slug: mangii-ai-billing-api
- baseURL: https://api.mangii.ai
  baseurl_source: declared
  description: The catalog API from Mangii — 1 operation(s) for catalog.
  name: Mangii Catalog API
  slug: mangii-ai-catalog-api
- baseURL: https://api.mangii.ai
  baseurl_source: declared
  description: The images API from Mangii — 1 operation(s) for images.
  name: Mangii Images API
  slug: mangii-ai-images-api
- baseURL: https://api.mangii.ai
  baseurl_source: declared
  description: The jobs API from Mangii — 1 operation(s) for jobs.
  name: Mangii Jobs API
  slug: mangii-ai-jobs-api
- baseURL: https://api.mangii.ai
  baseurl_source: declared
  description: The stories API from Mangii — 5 operation(s) for stories.
  name: Mangii Stories API
  slug: mangii-ai-stories-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/mangii-ai/capabilities/mangii-ai-capability-edges.yml
  title: Mangii Business Capability Map
  type: CapabilityMap
  url: capabilities/mangii-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mangii-ai/agentic-access/mangii-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mangii-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/mangii-ai/rules/mangii-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mangii-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mangii-ai/json-ld/mangii-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mangii-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mangii-ai/vocabulary/mangii-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mangii-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mangii-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mangii-ai/data-model/mangii-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mangii-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mangii-ai/conventions/mangii-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mangii-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/mangii-ai/conventions/mangii-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mangii-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mangii-ai/security/mangii-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mangii-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mangii-ai/errors/mangii-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mangii-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mangii-ai/conformance/mangii-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mangii-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mangii-ai/llms/mangii-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mangii-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/mangii-ai/a2a/mangii-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mangii-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mangii-ai/mcp/mangii-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mangii-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mangii-ai/well-known/mangii-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mangii-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/mangii-ai/well-known/mangii-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mangii-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mangii-ai/hosts/mangii-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mangii-ai-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://mangii.ai/blog
- group: auth
  href: https://artifacts.apis.io/mangii-ai/authentication/mangii-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mangii-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mangii-ai/security/mangii-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mangii-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mangii-ai/security/mangii-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mangii-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mangii.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://mangii.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mangii.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mangii.ai/terms
- group: operate
  title: ''
  type: Contact
  url: https://mangii.ai/contact
created: '2026-11-17'
description: Mangii is an AI-powered manga generation platform that transforms user prompts into illustrated manga panels, chapters, and public story proofs. Users can create stories by selecting from a variety of styles such as classic shonen, shojo romance, horror, Korean digital, realistic 3D, seinen, chibi, mecha, noir, and American superhero. The service offers a pricing model, style browsing, story ideas, and downloadable content, aiming to make manga creation accessible and customizable for creators worldwide.
image: https://mangii.ai/opengraph-image?044e28986cffac74
jsonld:
- class_count: 11
  name: Mangii Ai Context
  property_count: 35
  slug: mangii-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.mangii.ai.
  name: Mangii MCP Server
  slug: mangii-ai-mcp-yml
modified: '2026-11-17'
name: Mangii
nav: Providers
network: true
overview: 'Mangii publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing API, Catalog API, Images API, and 2 more. Tagged areas include Company, Artificial Intelligence, Manga, Generation, and Creative.


  The Mangii catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mangii''s developer surface includes engineering blog, authentication, pricing, and 24 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Mangii API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: mangii-ai-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.66
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 15.7
    discoverability: 76.7
    operational_transparency: 9.5
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mangii-ai/mangii-ai-2026-12-08T225917.png
security:
- kind: authentication
  name: Mangii Authentication
  slug: mangii-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mangii Domain Security
  slug: mangii-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Mangii Vulnerability Disclosure
  slug: mangii-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: mangii-ai-checkout-credits
  slug: mangii-ai-checkout-credits
  url: https://artifacts.apis.io/mangii-ai/skills/mangii-ai-checkout-credits.md
- name: mangii-ai-create-and-continue-story
  slug: mangii-ai-create-and-continue-story
  url: https://artifacts.apis.io/mangii-ai/skills/mangii-ai-create-and-continue-story.md
slug: mangii-ai
tags:
- Company
- Artificial Intelligence
- Manga
- Generation
- Creative
- Platform
website: https://mangii.ai/
---
