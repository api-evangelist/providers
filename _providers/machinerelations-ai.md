---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Machine Relations Agentic Access
  operation_count: 10
  slug: machinerelations-ai-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://machinerelations.ai/api/mri/v2
  baseurl_source: declared
  description: List the Index's buyer categories and question shapes, and read the ranked source domains AI answer engines cite for each one. Read-only, no API key.
  name: Machine Relations Categories API
  slug: machinerelations-ai-categories-api
- baseURL: https://machinerelations.ai/api/mri/v2
  baseurl_source: declared
  description: Look up how often AI answer engines cite one domain, overall and on each engine, with its rank and source role. Read-only, no API key.
  name: Machine Relations Domains API
  slug: machinerelations-ai-domains-api
- baseURL: https://machinerelations.ai/api/mri/v2
  baseurl_source: declared
  description: List the answer engines the Index monitors (ChatGPT, Claude, Gemini, Google AI Mode, Google AI Overviews and Perplexity) and read the sources each one cites most, overall or within a category. Read-on
  name: Machine Relations Engines API
  slug: machinerelations-ai-engines-api
- baseURL: https://machinerelations.ai/api/mri/v2
  baseurl_source: declared
  description: 'Describe the current Machine Relations Index release: its identity, evidence floor, interpretation guidance, licence and the endpoints available. Read-only, no API key.'
  name: Machine Relations Index API
  slug: machinerelations-ai-machine-relations-index-api-api
- baseURL: https://machinerelations.ai/api/mri/v2
  baseurl_source: declared
  description: 'Answer-Source Fidelity statements by engine: whether the cited page supports the AI''s claim beside the citation. Read-only, no API key.'
  name: Machine Relations Fidelity API
  slug: machinerelations-ai-fidelity-api
- baseURL: https://machinerelations.ai/api/mri/v2
  baseurl_source: declared
  description: The dated change log of observed answer-engine changes, kept separate from changes to how the Index itself collects data. Read-only, no API key.
  name: Machine Relations Engine Changes API
  slug: machinerelations-ai-engine-changes-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/machinerelations-ai/rate-limits/machinerelations-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/machinerelations-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/machinerelations-ai/plans/machinerelations-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/machinerelations-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/conventions/machinerelations-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/machinerelations-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/machinerelations-ai/authentication/machinerelations-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/machinerelations-ai-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://machinerelations.ai/developers#versioning-and-deprecation
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/lifecycle/machinerelations-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/machinerelations-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/errors/machinerelations-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/machinerelations-ai-error-codes.yml
- group: other
  href: https://artifacts.apis.io/machinerelations-ai/overlays/machinerelations-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/machinerelations-ai-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/machinerelations-ai/mcp/machinerelations-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/machinerelations-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/machinerelations-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/machinerelations-ai/integrations/machinerelations-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/machinerelations-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/machinerelations-ai/agentic-access/machinerelations-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/machinerelations-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/rules/machinerelations-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/machinerelations-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/json-ld/machinerelations-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/machinerelations-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/vocabulary/machinerelations-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/machinerelations-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/data-model/machinerelations-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/machinerelations-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/errors/machinerelations-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/machinerelations-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/machinerelations-ai/conformance/machinerelations-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/machinerelations-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/machinerelations-ai/llms/machinerelations-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/machinerelations-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/machinerelations-ai/mcp/machinerelations-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/machinerelations-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/machinerelations-ai/well-known/machinerelations-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/machinerelations-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/machinerelations-ai/hosts/machinerelations-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/machinerelations-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/machinerelations-ai/vendors/machinerelations-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/machinerelations-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/machinerelations-ai/security/machinerelations-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/machinerelations-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://machinerelations.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://machinerelations.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://machinerelations.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://machinerelations.ai/developers#endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://machinerelations.ai/developers#quickstart
- group: company
  title: ''
  type: About
  url: https://machinerelations.ai/about
- group: operate
  title: ''
  type: Support
  url: https://machinerelations.ai/contact
- group: company
  title: ''
  type: Newsroom
  url: https://machinerelations.ai/press
- group: company
  title: ''
  type: Blog
  url: https://machinerelations.ai/research
- group: company
  title: ''
  type: BlogRSS
  url: https://machinerelations.ai/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://machinerelations.ai/licensing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bramwell-Inc
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/Bramwell-Inc/machinerelations-plugins
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://machinerelations.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://machinerelations.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://machinerelations.ai/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://machinerelations.ai/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Machine Relations Research publishes the Machine Relations Index, a public measurement of which source domains ChatGPT, Claude, Gemini, Google AI Mode, Google AI Overviews and Perplexity cite when buyers ask questions. The Index is available as a read-only JSON API and a remote MCP server, both with no account or API key, and its data is licensed CC BY 4.0. The site also publishes a glossary, research library and evidence base. Jaxon Parrott, founder of AuthorityTech, The World's First Machine Relations Agency, coined Machine Relations in 2024. Machine Relations Research is owned by Bramwell, Inc.
image: https://machinerelations.ai/og/site/default.png
jsonld:
- class_count: 2
  name: Machinerelations Ai Context
  property_count: 4
  slug: machinerelations-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at machinerelations.ai; 8 tools listed.
  name: Machine Relations Index MCP server
  slug: machinerelations-mri
modified: '2026-12-24'
name: Machine Relations
nav: Providers
network: true
overview: 'Machine Relations publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Categories API, Domains API, Engines API, and 3 more. Tagged areas include Artificial Intelligence, Research, Marketing, Citations, and Machine-Relations.


  The Machine Relations catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Machine Relations'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Machine Relations Plans Pricing
  plan_count: 2
  slug: machinerelations-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Machine Relations Rate Limits
  slug: machinerelations-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Machine Relations API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: machinerelations-ai-rules
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 13.3
      score: 21.9
      weight: 0.15
    base: 52.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.74
  coverage:
    artifact_dirs: 28
    catalog_earned: 63.8
    catalog_earned_first_party: 16.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.1
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 62.8
    discoverability: 86.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/machinerelations-ai/machinerelations-ai-2026-12-08T225659.png
security:
- kind: authentication
  name: Machine Relations Authentication
  slug: machinerelations-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Machine Relations Domain Security
  slug: machinerelations-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: machine-relations-index
  slug: machinerelations-ai-machine-relations-index
  url: https://artifacts.apis.io/machinerelations-ai/skills/machinerelations-ai-machine-relations-index.md
- name: machine-relations
  slug: machinerelations-ai-machine-relations
  url: https://artifacts.apis.io/machinerelations-ai/skills/machinerelations-ai-machine-relations.md
- name: page-check
  slug: machinerelations-ai-page-check
  url: https://artifacts.apis.io/machinerelations-ai/skills/machinerelations-ai-page-check.md
slug: machinerelations-ai
tags:
- Artificial Intelligence
- Research
- Marketing
- Citations
- Machine-Relations
- Answer Engines
- Open Data
- MCP
website: https://machinerelations.ai/
---
