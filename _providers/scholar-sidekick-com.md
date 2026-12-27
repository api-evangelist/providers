---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Scholar Sidekick Agentic Access
  operation_count: 12
  slug: scholar-sidekick-com-agentic-access
  summary_line: 12 operations · 10 acting
api_count: 1
apis:
- baseURL: https://scholar-sidekick.com
  baseurl_source: declared
  description: Retraction and open-access lookups for a single identifier.
  name: Scholar Sidekick Checks API
  slug: scholar-sidekick-com-checks-api
- baseURL: https://scholar-sidekick.com
  baseurl_source: declared
  description: Export citations to manager-friendly formats.
  name: Scholar Sidekick Export API
  slug: scholar-sidekick-com-export-api
- baseURL: https://scholar-sidekick.com
  baseurl_source: declared
  description: Resolve identifiers and format citations.
  name: Scholar Sidekick Format API
  slug: scholar-sidekick-com-format-api
- baseURL: https://scholar-sidekick.com
  baseurl_source: declared
  description: Service status and diagnostic endpoints.
  name: Scholar Sidekick Health API
  slug: scholar-sidekick-com-health-api
- baseURL: https://scholar-sidekick.com
  baseurl_source: declared
  description: Pre-format primitives. Detect scholarly identifiers in free text, and resolve one identifier to normalized metadata — without running the formatter pipeline.
  name: Scholar Sidekick Resolve API
  slug: scholar-sidekick-com-resolve-api
- baseURL: https://scholar-sidekick.com
  baseurl_source: declared
  description: Discover and browse available CSL citation styles.
  name: Scholar Sidekick Styles API
  slug: scholar-sidekick-com-styles-api
- baseURL: https://scholar-sidekick.com
  baseurl_source: declared
  description: Verify a claimed citation against its resolved record (Phase 12i). Detects the dominant biomedical fabrication pattern documented in Topaz et al. (Lancet 2026, doi:10.1016/S0140-6736(26)00603-3).
  name: Scholar Sidekick Verify API
  slug: scholar-sidekick-com-verify-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/scholar-sidekick-com/capabilities/scholar-sidekick-com-capability-edges.yml
  title: Scholar Sidekick Business Capability Map
  type: CapabilityMap
  url: capabilities/scholar-sidekick-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/scholar-sidekick-com/agentic-access/scholar-sidekick-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scholar-sidekick-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/scholar-sidekick-com/rate-limits/scholar-sidekick-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scholar-sidekick-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scholar-sidekick-com/plans/scholar-sidekick-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scholar-sidekick-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/rules/scholar-sidekick-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scholar-sidekick-com-rules.yml
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/json-ld/scholar-sidekick-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scholar-sidekick-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/vocabulary/scholar-sidekick-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scholar-sidekick-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scholar-sidekick-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/data-model/scholar-sidekick-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scholar-sidekick-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/scholar-sidekick-com/changelog/scholar-sidekick-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scholar-sidekick-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/conventions/scholar-sidekick-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/scholar-sidekick-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/conventions/scholar-sidekick-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scholar-sidekick-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/scholar-sidekick-com/security/scholar-sidekick-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scholar-sidekick-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scholar-sidekick-com/authentication/scholar-sidekick-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scholar-sidekick-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/errors/scholar-sidekick-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scholar-sidekick-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scholar-sidekick-com/conformance/scholar-sidekick-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scholar-sidekick-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scholar-sidekick-com/llms/scholar-sidekick-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scholar-sidekick-com-llms.txt
- group: other
  href: https://artifacts.apis.io/scholar-sidekick-com/a2a/scholar-sidekick-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scholar-sidekick-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/scholar-sidekick-com/mcp/scholar-sidekick-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scholar-sidekick-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/scholar-sidekick-com/well-known/scholar-sidekick-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scholar-sidekick-com-security.txt
- group: agent
  href: https://artifacts.apis.io/scholar-sidekick-com/well-known/scholar-sidekick-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scholar-sidekick-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scholar-sidekick-com/hosts/scholar-sidekick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scholar-sidekick-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scholar-sidekick-com/vendors/scholar-sidekick-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scholar-sidekick-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scholar-sidekick.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scholar-sidekick.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://scholar-sidekick.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://scholar-sidekick.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://scholar-sidekick.com/mcp
- group: auth
  href: https://artifacts.apis.io/scholar-sidekick-com/security/scholar-sidekick-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scholar-sidekick-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scholar-sidekick-com/security/scholar-sidekick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scholar-sidekick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scholar-sidekick.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scholar-sidekick.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://scholar-sidekick.com/docs
- group: company
  title: ''
  type: About
  url: https://scholar-sidekick.com/about
- group: operate
  title: ''
  type: Support
  url: https://scholar-sidekick.com/help
created: '2026-11-23'
description: Scholar Sidekick provides free web tools and a paid API for formatting and verifying scholarly citations. It resolves identifiers like DOI, PMID, ISBN, and arXiv, offering deterministic output, versioned changelogs, and integration with AI assistants via an MCP server. Built by clinician-educator Mark Lavercombe in Australia, the service includes citation formatting, verification, open-access checking, and retraction detection, with a free tier and paid options via RapidAPI.
image: https://scholar-sidekick.com/opengraph-image
jsonld:
- class_count: 23
  name: Scholar Sidekick Com Context
  property_count: 116
  slug: scholar-sidekick-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at scholar-sidekick.com.
  name: Scholar Sidekick MCP Server
  slug: scholar-sidekick-com-mcp-yml
modified: '2026-11-23'
name: Scholar Sidekick
nav: Providers
network: true
overview: 'Scholar Sidekick publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Checks API, Export API, Format API, and 4 more. Tagged areas include Citations, Academic, Tools, Free, and Open Source.


  The Scholar Sidekick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scholar Sidekick''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, support, and 29 more developer resources.'
plans:
- name: Scholar Sidekick Plans Pricing
  plan_count: 4
  slug: scholar-sidekick-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 10
  name: Scholar Sidekick Rate Limits
  slug: scholar-sidekick-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Scholar Sidekick API Rules
  rule_count: 78
  severity_counts:
    error: 65
    hint: 0
    info: 5
    warn: 8
  slug: scholar-sidekick-com-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 18.4
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.79
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 59.8
    discoverability: 85.0
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Scholar Sidekick Authentication
  slug: scholar-sidekick-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scholar Sidekick Domain Security
  slug: scholar-sidekick-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scholar Sidekick Vulnerability Disclosure
  slug: scholar-sidekick-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scholar-sidekick-com
tags:
- Citations
- Academic
- Tools
- Free
- Open Source
website: https://scholar-sidekick.com/
---
