---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Scento Perfume API Agentic Access
  operation_count: 5
  slug: scento-agentic-access
  summary_line: 5 operations
api_count: 3
apis:
- baseURL: https://www.scento.com/api/perfume/v1
  baseurl_source: declared
  description: Free, read-only perfume and fragrance API from Scento with no key and no account. Search the perfume database, read a perfume's notes, scent family and profile, find scent neighbours and contrasts, lo
  name: Scento Perfume API
  slug: scento-perfume-api
- baseURL: https://www.scento.com/api
  baseurl_source: declared
  description: Agent checkout for Scento perfumes. An agent builds a bag as a checkout session using the Universal Commerce Protocol (UCP) or the Agentic Commerce Protocol (ACP), then either hands the buyer to Scent
  name: Scento Agent Checkout API
  slug: scento-agent-checkout-api
- description: Remote, read-only Model Context Protocol server exposing the same perfume answers as the Scento Perfume API as tools, with no authentication. Server card published at /.well-known/mcp.json.
  name: Scento Perfume MCP Server
  slug: scento-perfume-mcp-server
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: Agent checkout sessions, Agentic Commerce Protocol.
  name: Scento Perfume API ACP API
  slug: scento-acp-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: build a fragrance wardrobe. Same answer as the MCP tool `wardrobe-composer`.'
  name: Scento Perfume API Build a fragrance wardrobe API
  slug: scento-build-a-fragrance-wardrobe-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: compare perfumes side by side. Same answer as the MCP tool `perfume-contrast`.'
  name: Scento Perfume API Compare perfumes side by side API
  slug: scento-compare-perfumes-side-by-side-api
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Contrast API from Scento Perfume API, for contrast.
  name: Scento Perfume API Contrast API
  slug: scento-contrast-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: explain a note or ingredient. Same answer as the MCP tool `note-portrait`.'
  name: Scento Perfume API Explain a note or ingredient API
  slug: scento-explain-a-note-or-ingredient-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: explain a perfumery term. Same answer as the MCP tool `perfumery-lexicon`.'
  name: Scento Perfume API Explain a perfumery term API
  slug: scento-explain-a-perfumery-term-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: explore fragrance families. Same answer as the MCP tool `family-map`.'
  name: Scento Perfume API Explore fragrance families API
  slug: scento-explore-fragrance-families-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: find perfumes by note. Same answer as the MCP tool `material-match`.'
  name: Scento Perfume API Find perfumes by note API
  slug: scento-find-perfumes-by-note-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: find similar perfumes. Same answer as the MCP tool `scent-neighbours`.'
  name: Scento Perfume API Find similar perfumes API
  slug: scento-find-similar-perfumes-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: get a perfume''s notes and profile. Same answer as the MCP tool `perfume-portrait`.'
  name: Scento Perfume API Get a perfume's notes and profile API
  slug: scento-get-a-perfume-s-notes-and-profile-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: Pay a checkout session by card through Stripe (Machine Payments Protocol).
  name: Scento Perfume API Payments API
  slug: scento-payments-api
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Perfume portrait API from Scento Perfume API, for perfume portrait.
  name: Scento Perfume API Perfume portrait API
  slug: scento-perfume-portrait-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: pick perfumes for an occasion. Same answer as the MCP tool `occasion-edit`.'
  name: Scento Perfume API Pick perfumes for an occasion API
  slug: scento-pick-perfumes-for-an-occasion-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: profile a perfume house. Same answer as the MCP tool `house-portrait`.'
  name: Scento Perfume API Profile a perfume house API
  slug: scento-profile-a-perfume-house-api
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Scent neighbours API from Scento Perfume API, for scent neighbours.
  name: Scento Perfume API Scent neighbours API
  slug: scento-scent-neighbours-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: search perfumes, houses and notes. Same answer as the MCP tool `perfume-search`.'
  name: Scento Perfume API Search perfumes, houses and notes API
  slug: scento-search-perfumes-houses-and-notes-api
- baseURL: https://www.scento.com/api/compendium/v1
  baseurl_source: declared
  description: The Search the Compendium API from Scento Perfume API, for search the compendium.
  name: Scento Perfume API Search the Compendium API
  slug: scento-search-the-compendium-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: 'Perfume and fragrance API route: search the Scento journal. Same answer as the MCP tool `journal-search`.'
  name: Scento Perfume API Search the Scento journal API
  slug: scento-search-the-scento-journal-api
- baseURL: https://www.scento.com
  baseurl_source: declared
  description: Agent checkout sessions, Universal Commerce Protocol.
  name: Scento Perfume API UCP API
  slug: scento-ucp-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/scento/capabilities/scento-capability-edges.yml
  title: Scento Perfume API Business Capability Map
  type: CapabilityMap
  url: capabilities/scento-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/scento/plans/scento-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scento-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scento/json-ld/scento-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scento-context.jsonld
- group: design
  href: https://artifacts.apis.io/scento/conventions/scento-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scento-conventions.yml
- group: build
  href: https://artifacts.apis.io/scento/mcp/scento-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/scento-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/scento/mcp/scento-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scento-mcp.yml
- group: build
  href: https://artifacts.apis.io/scento/packages/scento-packages.yml
  title: ''
  type: SDKs
  url: packages/scento-packages.yml
- group: build
  href: https://artifacts.apis.io/scento/packages/scento-packages.yml
  title: ''
  type: Packages
  url: packages/scento-packages.yml
- group: agent
  href: https://artifacts.apis.io/scento/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/scento/authentication/scento-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scento-authentication.yml
- group: other
  href: https://artifacts.apis.io/scento/a2a/scento-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/scento-a2a.yml
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-dealroom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-dealroom-security.txt
- group: build
  href: https://artifacts.apis.io/scento/integrations/scento-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/scento-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://www.scento.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://www.scento.com/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-issuu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-issuu-security.txt
- group: company
  title: ''
  type: Newsroom
  url: https://www.scento.com/newsroom
- group: design
  href: https://artifacts.apis.io/scento/data-model/scento-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scento-data-model.yml
- group: agent
  href: https://artifacts.apis.io/scento/agentic-access/scento-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scento-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scento/rules/scento-rules.yml
  title: ''
  type: Spectral
  url: rules/scento-rules.yml
- group: design
  href: https://artifacts.apis.io/scento/vocabulary/scento-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scento-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://www.scento.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/scento/errors/scento-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scento-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scento/conformance/scento-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scento-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scento/llms/scento-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scento-llms.txt
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-security.txt
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-help-security.txt
- group: auth
  href: https://artifacts.apis.io/scento/well-known/scento-bsky-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scento-bsky-security.txt
- group: agent
  href: https://artifacts.apis.io/scento/well-known/scento-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scento-well-known.yml
- group: other
  href: https://artifacts.apis.io/scento/hosts/scento-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scento-hosts.yml
- group: other
  href: https://artifacts.apis.io/scento/vendors/scento-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scento-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scento.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.scento.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scento.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.scento.com/blog
- group: auth
  href: https://artifacts.apis.io/scento/security/scento-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scento-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scento/security/scento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scento-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scento.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.scento.com/developers
- group: commercial
  href: https://artifacts.apis.io/scento/terms/scento-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scento-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scento/privacy/scento-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scento-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scento/eligibility/scento-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scento-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scento/ai-preferences/scento-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scento-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scento/data-license/scento-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scento-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://scento.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.scento.com/.well-known/agent-skills/index.json
created: '2026-10-20'
description: Scento is a Paris-based online perfume retailer (Scento International LTD) selling authentic designer and niche fragrances as hand-decanted 2 ml, 5 ml and 8 ml vials and 30 ml bottles across Europe. It publishes the Scento Perfume API, a free, keyless, read-only perfume and fragrance database API (notes, scent families, similar perfumes, raw materials and houses) described by OpenAPI 3.1 and mirrored by a remote MCP server, plus an agent checkout that supports UCP, ACP and the Machine Payments Protocol.
image: https://www.scento.com/images/scento-luxury-niche-perfume-decants.webp
json_schemas:
- name: Folio
  property_count: 0
  slug: scento-folio
- name: PaidOrder
  property_count: 4
  slug: scento-paid-order
jsonld:
- class_count: 4
  name: Scento Context
  property_count: 15
  slug: scento-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.scento.com; 12 tools listed.
  name: Scento Perfume MCP Server
  slug: scento-perfume-mcp-server
modified: '2026-12-03'
name: Scento Perfume API
nav: Providers
network: true
overview: 'Scento Perfume API publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Scento Perfume API, Scento Agent Checkout API, ACP API, and 19 more. Tagged areas include Company, E-Commerce, Fragrance, and Decant.


  The Scento Perfume API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Scento Perfume API''s developer surface includes authentication, API reference, support, engineering blog, documentation, and 41 more developer resources.'
plans:
- name: Scento Perfume API Plans Pricing
  plan_count: 1
  slug: scento-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Scento Perfume API Rate Limits
  slug: scento-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Scento Perfume API API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 5
  slug: scento-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.04
  coverage:
    artifact_dirs: 35
    catalog_earned: 62.2
    catalog_earned_first_party: 8.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 48.1
    discoverability: 83.3
    operational_transparency: 9.5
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
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scento/scento-2026-11-03T142811.png
security:
- kind: authentication
  name: Scento Perfume API Authentication
  slug: scento-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scento Perfume API Domain Security
  slug: scento-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Scento Perfume API Vulnerability Disclosure
  slug: scento-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: scento-contrast
  slug: scento-contrast
  url: https://artifacts.apis.io/scento/skills/scento-contrast.md
slug: scento
tags:
- Company
- E-Commerce
- Fragrance
- Decant
website: https://www.scento.com
---
