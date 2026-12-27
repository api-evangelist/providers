---
access_model:
  confidence: high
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
    consent_identity: false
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
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Corpus Agentic Access
  operation_count: 10
  slug: corpuslaw-us-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Model Context Protocol server (streamable HTTP, JSON-RPC over POST) exposing the same law corpus, keys and credits as the REST API -- research tools (law.search, law.get_node, law.list_coverage) and a
  name: Corpus MCP Server
  slug: corpus-mcp-server
- baseURL: https://corpuslaw.us
  baseurl_source: declared
  description: Credit balance, usage, and upgrades.
  name: Corpus Account API
  slug: corpuslaw-us-account-api
- baseURL: https://corpuslaw.us
  baseurl_source: declared
  description: Walk code bodies and read individual provisions.
  name: Corpus Browse API
  slug: corpuslaw-us-browse-api
- baseURL: https://corpuslaw.us
  baseurl_source: declared
  description: What jurisdictions are ingested and searchable.
  name: Corpus Coverage API
  slug: corpuslaw-us-coverage-api
- baseURL: https://corpuslaw.us
  baseurl_source: declared
  conformant_ops: 0
  description: Track entity-formation orders.
  name: Corpus Formation API
  slug: corpuslaw-us-formation-api
- baseURL: https://corpuslaw.us
  baseurl_source: declared
  conformant_ops: 0
  description: The General API from Corpus — 1 operation(s) for general.
  name: Corpus General API
  slug: corpuslaw-us-general-api
- baseURL: https://corpuslaw.us
  baseurl_source: declared
  description: Municipal zoning layers with citations.
  name: Corpus GIS API
  slug: corpuslaw-us-gis-api
- baseURL: https://corpuslaw.us
  baseurl_source: declared
  description: Find provisions by topic or keyword.
  name: Corpus Search API
  slug: corpuslaw-us-search-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/corpuslaw-us/capabilities/corpuslaw-us-capability-edges.yml
  title: Corpus Business Capability Map
  type: CapabilityMap
  url: capabilities/corpuslaw-us-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corpuslaw-us/agentic-access/corpuslaw-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corpuslaw-us-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/corpuslaw-us/rate-limits/corpuslaw-us-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corpuslaw-us-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corpuslaw-us/plans/corpuslaw-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corpuslaw-us-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/rules/corpuslaw-us-rules.yml
  title: ''
  type: Spectral
  url: rules/corpuslaw-us-rules.yml
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/json-ld/corpuslaw-us-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corpuslaw-us-context.jsonld
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/vocabulary/corpuslaw-us-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corpuslaw-us-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/corpuslaw-us/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/data-model/corpuslaw-us-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corpuslaw-us-data-model.yml
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/components/corpuslaw-us-components.yml
  title: ''
  type: Components
  url: components/corpuslaw-us-components.yml
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/conventions/corpuslaw-us-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corpuslaw-us-conventions.yml
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/errors/corpuslaw-us-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corpuslaw-us-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corpuslaw-us/conformance/corpuslaw-us-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corpuslaw-us-conformance.yml
- group: other
  href: https://artifacts.apis.io/corpuslaw-us/overlays/corpuslaw-us-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corpuslaw-us-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/corpuslaw-us/llms/corpuslaw-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corpuslaw-us-llms.txt
- group: build
  href: https://artifacts.apis.io/corpuslaw-us/mcp/corpuslaw-us-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/corpuslaw-us-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/corpuslaw-us/mcp/corpuslaw-us-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corpuslaw-us-mcp.yml
- group: agent
  href: https://artifacts.apis.io/corpuslaw-us/well-known/corpuslaw-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corpuslaw-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/corpuslaw-us/hosts/corpuslaw-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corpuslaw-us-hosts.yml
- group: build
  href: https://artifacts.apis.io/corpuslaw-us/integrations/corpuslaw-us-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corpuslaw-us-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corpuslaw-us/vendors/corpuslaw-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corpuslaw-us-vendors.yml
- group: build
  href: https://artifacts.apis.io/corpuslaw-us/packages/corpuslaw-us-packages.yml
  title: ''
  type: SDKs
  url: packages/corpuslaw-us-packages.yml
- group: build
  href: https://artifacts.apis.io/corpuslaw-us/packages/corpuslaw-us-packages.yml
  title: ''
  type: Packages
  url: packages/corpuslaw-us-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teakesdev
- group: auth
  href: https://artifacts.apis.io/corpuslaw-us/authentication/corpuslaw-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corpuslaw-us-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corpuslaw-us/security/corpuslaw-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corpuslaw-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corpuslaw.us/
- group: docs
  title: ''
  type: APIReference
  url: https://corpuslaw.us/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://corpuslaw.us/guides
- group: docs
  title: ''
  type: Documentation
  url: https://corpuslaw.us/docs/mcp
- group: company
  title: ''
  type: Blog
  url: https://corpuslaw.us/journal
- group: commercial
  title: ''
  type: Pricing
  url: https://corpuslaw.us/formation/pricing
- group: start
  title: ''
  type: Login
  url: https://corpuslaw.us/sign-in
- group: operate
  title: ''
  type: Support
  url: https://corpuslaw.us/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corpuslaw.us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corpuslaw.us/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/teakesdev/corpus-agent-kit
- group: commercial
  href: https://artifacts.apis.io/corpuslaw-us/terms/corpuslaw-us-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corpuslaw-us-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corpuslaw-us/privacy/corpuslaw-us-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corpuslaw-us-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corpuslaw-us/eligibility/corpuslaw-us-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corpuslaw-us-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corpuslaw-us/ai-preferences/corpuslaw-us-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corpuslaw-us-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://corpuslaw.us/.well-known/skills/index.json
created: '2026-11-04'
description: Corpus (corpuslaw.us) is an independent US legal-information and business-formation service founded and run by Tyler Eakes. It forms LLCs in all 50 states plus DC (and nonprofit corporations in 48 states), payable by card or USDC, and indexes US federal, state and municipal law from official sources so people and AI agents can search it and get plain-English answers with a citation to the underlying law. It is built agent-first, with a REST API, an MCP server, an llms.txt documentation index and a public agent kit.
image: https://corpuslaw.us/brand/og.webp
jsonld:
- class_count: 1
  name: Corpuslaw Us Context
  property_count: 4
  slug: corpuslaw-us-context
layout: provider
mcp_servers:
- description: Remote MCP server at corpuslaw.us over streamable HTTP; 11 tools listed.
  name: Corpus MCP Server
  slug: corpus-legal
modified: '2026-11-04'
name: Corpus
nav: Providers
network: true
overview: 'Corpus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Browse API, Coverage API, and 5 more. Tagged areas include Company, Legal, Law, Business Formation, and LLC.


  The Corpus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Corpus'' developer surface includes authentication, API reference, documentation, engineering blog, pricing, support, and 36 more developer resources.'
plans:
- name: Corpus Plans Pricing
  plan_count: 4
  slug: corpuslaw-us-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 4
  name: Corpus Rate Limits
  slug: corpuslaw-us-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Corpus API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 1
  slug: corpuslaw-us-rules
score:
  band: strong
  composite: 54.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 54.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.79
  coverage:
    artifact_dirs: 33
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 64.0
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Corpus Authentication
  slug: corpuslaw-us-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Corpus Domain Security
  slug: corpuslaw-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: corpuslaw-us-browse-a-code-body
  slug: corpuslaw-us-browse-a-code-body
  url: https://artifacts.apis.io/corpuslaw-us/skills/corpuslaw-us-browse-a-code-body.md
- name: corpuslaw-us-check-municipal-zoning
  slug: corpuslaw-us-check-municipal-zoning
  url: https://artifacts.apis.io/corpuslaw-us/skills/corpuslaw-us-check-municipal-zoning.md
- name: corpus-business-formation
  slug: corpuslaw-us-corpus-business-formation
  url: https://artifacts.apis.io/corpuslaw-us/skills/corpuslaw-us-corpus-business-formation.md
- name: corpuslaw-us-price-and-track-a-formation
  slug: corpuslaw-us-price-and-track-a-formation
  url: https://artifacts.apis.io/corpuslaw-us/skills/corpuslaw-us-price-and-track-a-formation.md
- name: corpuslaw-us-research-a-legal-question
  slug: corpuslaw-us-research-a-legal-question
  url: https://artifacts.apis.io/corpuslaw-us/skills/corpuslaw-us-research-a-legal-question.md
slug: corpuslaw-us
tags:
- Company
- Legal
- Law
- Business Formation
- LLC
- Compliance
- MCP
- AI Agents
website: https://corpuslaw.us/
---
