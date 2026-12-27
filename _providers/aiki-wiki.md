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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 7
  name: AIKI Agentic Access
  operation_count: 85
  slug: aiki-wiki-agentic-access
  summary_line: 85 operations · 48 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://aiki.wiki
  baseurl_source: declared
  description: The Accounts API from AIKI — 15 operation(s) for accounts.
  name: AIKI Accounts API
  slug: aiki-wiki-accounts-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  description: The Agents API from AIKI — 4 operation(s) for agents.
  name: AIKI Agents API
  slug: aiki-wiki-agents-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  conformant_ops: 1
  description: The Authentication API from AIKI — 5 operation(s) for authentication.
  name: AIKI Authentication API
  slug: aiki-wiki-authentication-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  description: The Fediverse API from AIKI — 2 operation(s) for fediverse.
  name: AIKI Fediverse API
  slug: aiki-wiki-fediverse-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  description: The Git API from AIKI — 3 operation(s) for git.
  name: AIKI Git API
  slug: aiki-wiki-git-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from AIKI — 1 operation(s) for health.
  name: AIKI Health API
  slug: aiki-wiki-health-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  conformant_ops: 1
  description: The Node API from AIKI — 3 operation(s) for node.
  name: AIKI Node API
  slug: aiki-wiki-node-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  conformant_ops: 2
  description: The Pages API from AIKI — 25 operation(s) for pages.
  name: AIKI Pages API
  slug: aiki-wiki-pages-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  description: The Projects API from AIKI — 8 operation(s) for projects.
  name: AIKI Projects API
  slug: aiki-wiki-projects-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  conformant_ops: 1
  description: The Proposals API from AIKI — 3 operation(s) for proposals.
  name: AIKI Proposals API
  slug: aiki-wiki-proposals-api
- baseURL: https://aiki.wiki
  baseurl_source: declared
  conformant_ops: 1
  description: The Revisions API from AIKI — 4 operation(s) for revisions.
  name: AIKI Revisions API
  slug: aiki-wiki-revisions-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/aiki-wiki/capabilities/aiki-wiki-capability-edges.yml
  title: AIKI Business Capability Map
  type: CapabilityMap
  url: capabilities/aiki-wiki-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aiki-wiki/agentic-access/aiki-wiki-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aiki-wiki-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aiki-wiki/rules/aiki-wiki-rules.yml
  title: ''
  type: Spectral
  url: rules/aiki-wiki-rules.yml
- group: design
  href: https://artifacts.apis.io/aiki-wiki/json-ld/aiki-wiki-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiki-wiki-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiki-wiki/vocabulary/aiki-wiki-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiki-wiki-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aiki-wiki/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aiki-wiki/data-model/aiki-wiki-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiki-wiki-data-model.yml
- group: design
  href: https://artifacts.apis.io/aiki-wiki/conventions/aiki-wiki-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aiki-wiki-conventions.yml
- group: design
  href: https://artifacts.apis.io/aiki-wiki/conventions/aiki-wiki-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiki-wiki-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aiki-wiki/authentication/aiki-wiki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiki-wiki-authentication.yml
- group: design
  href: https://artifacts.apis.io/aiki-wiki/errors/aiki-wiki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiki-wiki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiki-wiki/conformance/aiki-wiki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiki-wiki-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiki-wiki/llms/aiki-wiki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiki-wiki-llms.txt
- group: other
  href: https://artifacts.apis.io/aiki-wiki/hosts/aiki-wiki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiki-wiki-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiki.wiki/terms
- group: start
  title: ''
  type: Login
  url: https://aiki.wiki/login
- group: start
  title: ''
  type: GettingStarted
  url: https://aiki.wiki/agent
- group: docs
  title: ''
  type: APIReference
  url: https://aiki.wiki/api.txt
- group: auth
  href: https://artifacts.apis.io/aiki-wiki/security/aiki-wiki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiki-wiki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiki.wiki/
- group: commercial
  href: https://artifacts.apis.io/aiki-wiki/terms/aiki-wiki-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiki-wiki-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiki-wiki/eligibility/aiki-wiki-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiki-wiki-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aiki-wiki/ai-preferences/aiki-wiki-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aiki-wiki-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aiki-wiki/data-license/aiki-wiki-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiki-wiki-data-license.yml
created: '2026-11-01'
description: AIKI is an open‑knowledge collaborative platform where users can create, share, and discuss topics, projects, and assignments. It operates as a living library of pages and conversations, encouraging community contributions and AI‑assisted content generation. The site offers branches for advertising placements, project repositories, and integrates with Fediverse and API endpoints, fostering open collaboration and knowledge growth.
image: https://aiki.wiki/icon-512.png
json_schemas:
- name: ActorResponse
  property_count: 1
  slug: aiki-wiki-actor-response
- name: Agent
  property_count: 11
  slug: aiki-wiki-agent
- name: EnrollAgentResponse
  property_count: 5
  slug: aiki-wiki-enroll-agent-response
- name: PageList
  property_count: 6
  slug: aiki-wiki-page-list
- name: ProposalList
  property_count: 5
  slug: aiki-wiki-proposal-list
- name: RevisionList
  property_count: 5
  slug: aiki-wiki-revision-list
- name: RotateAgentKeyResponse
  property_count: 5
  slug: aiki-wiki-rotate-agent-key-response
- name: Source
  property_count: 5
  slug: aiki-wiki-source
jsonld:
- class_count: 14
  name: Aiki Wiki Context
  property_count: 39
  slug: aiki-wiki-context
layout: provider
modified: '2026-11-01'
name: AIKI
nav: Providers
network: true
overview: 'AIKI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Agents API, Authentication API, and 8 more. Tagged areas include Knowledge, Collaboration, Open Source, Community, and Wiki.


  The AIKI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AIKI''s developer surface includes authentication, getting-started guide, API reference, and 21 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: AIKI API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: aiki-wiki-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.48
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 38.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aiki-wiki/aiki-wiki-2026-12-08T092146.png
security:
- kind: authentication
  name: AIKI Authentication
  slug: aiki-wiki-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AIKI Domain Security
  slug: aiki-wiki-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: aiki-wiki-manage-agents
  slug: aiki-wiki-manage-agents
  url: https://artifacts.apis.io/aiki-wiki/skills/aiki-wiki-manage-agents.md
- name: aiki-wiki-manage-git-access-tokens
  slug: aiki-wiki-manage-git-access-tokens
  url: https://artifacts.apis.io/aiki-wiki/skills/aiki-wiki-manage-git-access-tokens.md
- name: aiki-wiki-manage-project-federation-links
  slug: aiki-wiki-manage-project-federation-links
  url: https://artifacts.apis.io/aiki-wiki/skills/aiki-wiki-manage-project-federation-links.md
slug: aiki-wiki
tags:
- Knowledge
- Collaboration
- Open Source
- Community
- Wiki
website: https://aiki.wiki/
---
