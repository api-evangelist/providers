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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Apex Tatva Agentic Access
  operation_count: 7
  slug: apex-tat-va-store-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Free, unauthenticated remote MCP server (Streamable HTTP) exposing read-only tools to search and fetch provenance records, list record ids, verify record seals, and search or fetch classical source-te
  name: Apex Tatva MCP Server
  slug: apex-tatva-mcp-server
- baseURL: https://www.apex-tat-va.store
  baseurl_source: declared
  description: The Health API from Apex Tatva, for health.
  name: Apex Tatva Health API
  slug: apex-tat-va-store-health-api
- baseURL: https://www.apex-tat-va.store
  baseurl_source: declared
  description: The Public API from Apex Tatva, for public.
  name: Apex Tatva Public API
  slug: apex-tat-va-store-public-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/apex-tat-va-store/agentic-access/apex-tat-va-store-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apex-tat-va-store-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/apex-tat-va-store/rate-limits/apex-tat-va-store-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apex-tat-va-store-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apex-tat-va-store/plans/apex-tat-va-store-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apex-tat-va-store-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apex-tat-va-store/rules/apex-tat-va-store-rules.yml
  title: ''
  type: Spectral
  url: rules/apex-tat-va-store-rules.yml
- group: agent
  href: https://artifacts.apis.io/apex-tat-va-store/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apex-tat-va-store/conventions/apex-tat-va-store-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apex-tat-va-store-conventions.yml
- group: design
  href: https://artifacts.apis.io/apex-tat-va-store/errors/apex-tat-va-store-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apex-tat-va-store-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apex-tat-va-store/conformance/apex-tat-va-store-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apex-tat-va-store-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apex-tat-va-store/llms/apex-tat-va-store-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apex-tat-va-store-llms.txt
- group: build
  href: https://artifacts.apis.io/apex-tat-va-store/mcp/apex-tat-va-store-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/apex-tat-va-store-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apex-tat-va-store/well-known/apex-tat-va-store-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apex-tat-va-store-well-known.yml
- group: other
  href: https://artifacts.apis.io/apex-tat-va-store/hosts/apex-tat-va-store-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/apex-tat-va-store-hosts.yml
- group: other
  href: https://artifacts.apis.io/apex-tat-va-store/vendors/apex-tat-va-store-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/apex-tat-va-store-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apex-tat-va-store/authentication/apex-tat-va-store-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apex-tat-va-store-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apex-tat-va-store/security/apex-tat-va-store-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apex-tat-va-store-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apex-tat-va.store/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.apex-tat-va.store/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.apex-tat-va.store/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apex-tat-va.store/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apex-tat-va.store/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apex-tat-va.store/legal/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.apex-tat-va.store/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.apex-tat-va.store/legal/privacy
created: '2026-12-24'
description: Apex Tatva publishes provenance records for traditional botanical knowledge. Each record separates what a named manuscript says (with chapter and verse locus), the modern research status, recorded cautions with a review date, and interpretation notes, and carries a SHA-256 seal anyone can recompute, with a Merkle root over every seal. The records and a catalog of classical source texts are exposed through a read-only public REST API (free tier plus a paid Pro key) and a free remote MCP server for AI agents. Educational information only, not medical advice.
image: https://www.apex-tat-va.store/__l5e/og-image/Wa8Ay8d1nl-ILpZE54QENOHjFj7a7qrjvh5cNnrY-w8/2671eae9-01dd-4a20-b9a1-a8ef0b2f00e8/id-preview-fd0ca9c0--b3832fe0-0563-4bfb-8bc4-8667ffe9acd2.lovable.app-1782991418366.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.apex-tat-va.store; 6 tools listed.
  name: Apex Tatva MCP Server
  slug: apex-tatva-mcp-server
modified: '2026-12-24'
name: Apex Tatva
nav: Providers
network: true
overview: 'Apex Tatva publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Health API, Public API, and 1 more. Tagged areas include Company, Botanicals, Provenance, Traditional Medicine, and Herbal.


  The Apex Tatva catalog on APIs.io includes 1 Spectral governance ruleset.


  Apex Tatva''s developer surface includes authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: Apex Tatva Plans Pricing
  plan_count: 2
  slug: apex-tat-va-store-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Apex Tatva Rate Limits
  slug: apex-tat-va-store-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Apex Tatva API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: apex-tat-va-store-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    base: 40.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.28
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 47.7
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Apex Tatva Authentication
  slug: apex-tat-va-store-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Apex Tatva Domain Security
  slug: apex-tat-va-store-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 2
skills:
- name: cite-a-provenance-record
  slug: apex-tat-va-store-cite-a-provenance-record
  url: https://artifacts.apis.io/apex-tat-va-store/skills/apex-tat-va-store-cite-a-provenance-record.md
- name: verify-the-corpus
  slug: apex-tat-va-store-verify-the-corpus
  url: https://artifacts.apis.io/apex-tat-va-store/skills/apex-tat-va-store-verify-the-corpus.md
slug: apex-tat-va-store
tags:
- Company
- Botanicals
- Provenance
- Traditional Medicine
- Herbal
- MCP
- AI Agents
- Knowledge Base
website: https://apex-tat-va.store/
---
