---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: CompatAir Agentic Access
  operation_count: 9
  slug: compatair-fr-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 2
apis:
- baseURL: https://compatair.fr
  baseurl_source: declared
  conformant_ops: 1
  description: The Changefeed API from CompatAir — 1 operation(s) for changefeed.
  name: CompatAir Changefeed API
  slug: compatair-fr-changefeed-api
- baseURL: https://compatair.fr
  baseurl_source: declared
  description: The Compatibility API from CompatAir — 2 operation(s) for compatibility.
  name: CompatAir Compatibility API
  slug: compatair-fr-compatibility-api
- baseURL: https://compatair.fr
  baseurl_source: declared
  description: The Evidence API from CompatAir — 1 operation(s) for evidence.
  name: CompatAir Evidence API
  slug: compatair-fr-evidence-api
- baseURL: https://compatair.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Search API from CompatAir — 4 operation(s) for search.
  name: CompatAir Search API
  slug: compatair-fr-search-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/compatair-fr/agentic-access/compatair-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/compatair-fr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/compatair-fr/rate-limits/compatair-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compatair-fr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/compatair-fr/rules/compatair-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/compatair-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/compatair-fr/json-ld/compatair-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/compatair-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/compatair-fr/vocabulary/compatair-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/compatair-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/compatair-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/compatair-fr/data-model/compatair-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/compatair-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/compatair-fr/conventions/compatair-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compatair-fr-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://compatair.fr/securite/
- group: operate
  title: ''
  type: StatusPage
  url: https://compatair.fr/mcp-health
- group: design
  href: https://artifacts.apis.io/compatair-fr/lifecycle/compatair-fr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compatair-fr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compatair-fr/errors/compatair-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/compatair-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/compatair-fr/conformance/compatair-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compatair-fr-conformance.yml
- group: other
  href: https://artifacts.apis.io/compatair-fr/overlays/compatair-fr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/compatair-fr-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/compatair-fr/llms/compatair-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compatair-fr-llms.txt
- group: build
  href: https://artifacts.apis.io/compatair-fr/mcp/compatair-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/compatair-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/compatair-fr/mcp/compatair-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compatair-fr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/compatair-fr/well-known/compatair-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/compatair-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/compatair-fr/well-known/compatair-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compatair-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/compatair-fr/hosts/compatair-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compatair-fr-hosts.yml
- group: auth
  href: https://artifacts.apis.io/compatair-fr/security/compatair-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/compatair-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/compatair-fr/security/compatair-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compatair-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compatair.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://compatair.fr/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://compatair.fr/api/
- group: docs
  title: ''
  type: MCPDocumentation
  url: https://compatair.fr/mcp-documentation/
- group: operate
  title: ''
  type: Support
  url: https://compatair.fr/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/l0gfr
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/l0gfr/compatair
- group: auth
  title: ''
  type: TrustCenter
  url: https://compatair.fr/confiance/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compatair.fr/confidentialite/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://compatair.fr/mentions-legales/
- group: other
  title: ''
  type: CookiePolicy
  url: https://compatair.fr/cookies/
- group: other
  href: https://artifacts.apis.io/compatair-fr/privacy/compatair-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compatair-fr-privacy-policy.yml
created: '2026-11-04'
description: CompatAir (compatair.fr) is a French public catalogue and calculator that checks whether an air compressor can supply pneumatic tools, comparing each tool's air consumption to the compressor's free air delivery (FAD) at working pressure, citing manufacturer sources and showing missing data. It documents 5,159 compressors and 20,087 pneumatic tools, and publishes a read-only compatibility API (OpenAPI contract, limited to 120 requests per minute per address), an MCP server and a UCP interface for AI agents. The site is operated by l0g, Olivier Laurelli, entrepreneur individuel (EI), SIREN 809005010, Chartres, France.
image: https://compatair.fr/social/accueil.png
json_schemas:
- name: ChangefeedResult
  property_count: 13
  slug: compatair-fr-changefeed-result
- name: CompatibilityResult
  property_count: 27
  slug: compatair-fr-compatibility-result
- name: EvidenceResult
  property_count: 15
  slug: compatair-fr-evidence-result
- name: ReceiptVerification
  property_count: 0
  slug: compatair-fr-receipt-verification
- name: SearchResult
  property_count: 13
  slug: compatair-fr-search-result
jsonld:
- class_count: 9
  name: Compatair Fr Context
  property_count: 52
  slug: compatair-fr-context
layout: provider
mcp_servers:
- description: Read-only, deterministic pneumatic compatibility data with canonical CompatAir URLs and evidence.
  name: CompatAir MCP server
  slug: compatair-mcp-core
modified: '2026-11-04'
name: CompatAir
nav: Providers
network: true
overview: 'CompatAir publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Changefeed API, Compatibility API, Evidence API, and 1 more. Tagged areas include Company, Air Compressors, Pneumatic Tools, Compatibility, and Product Data.


  The CompatAir catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CompatAir''s developer surface includes documentation, API reference, support, and 31 more developer resources.'
plans:
- name: CompatAir Plans Pricing
  plan_count: 0
  slug: compatair-fr-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: CompatAir Rate Limits
  slug: compatair-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: CompatAir API Rules
  rule_count: 38
  severity_counts:
    error: 33
    hint: 0
    info: 2
    warn: 3
  slug: compatair-fr-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 62.0
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CompatAir Authentication
  slug: compatair-fr-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CompatAir Domain Security
  slug: compatair-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: CompatAir Vulnerability Disclosure
  slug: compatair-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: check-compressor-tool-compatibility
  slug: compatair-fr-check-compressor-tool-compatibility
  url: https://artifacts.apis.io/compatair-fr/skills/compatair-fr-check-compressor-tool-compatibility.md
- name: evaluate-complete-configuration-ucp
  slug: compatair-fr-evaluate-complete-configuration-ucp
  url: https://artifacts.apis.io/compatair-fr/skills/compatair-fr-evaluate-complete-configuration-ucp.md
- name: search-catalog-and-knowledge
  slug: compatair-fr-search-catalog-and-knowledge
  url: https://artifacts.apis.io/compatair-fr/skills/compatair-fr-search-catalog-and-knowledge.md
- name: track-catalog-changes
  slug: compatair-fr-track-catalog-changes
  url: https://artifacts.apis.io/compatair-fr/skills/compatair-fr-track-catalog-changes.md
slug: compatair-fr
tags:
- Company
- Air Compressors
- Pneumatic Tools
- Compatibility
- Product Data
- Industrial Equipment
- MCP
- France
website: https://compatair.fr/
---
