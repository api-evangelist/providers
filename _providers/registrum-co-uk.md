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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Registrum Agentic Access
  operation_count: 26
  slug: registrum-co-uk-agentic-access
  summary_line: 26 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.registrum.co.uk
  baseurl_source: declared
  description: Registrum API provides UK Companies House data, financials, director networks, and enriched company profiles.
  name: Registrum API
  slug: registrum-api
- description: Keyless hosted MCP server exposing Registrum's Companies House tools (company search, profile, financials, directors, network, PSC, compliance) to MCP clients such as Claude, Cursor and ChatGPT connec
  name: Registrum MCP Server
  slug: registrum-mcp
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/registrum-co-uk/agentic-access/registrum-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/registrum-co-uk-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/registrum-co-uk/rate-limits/registrum-co-uk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/registrum-co-uk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/registrum-co-uk/plans/registrum-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/registrum-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/registrum-co-uk/rules/registrum-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/registrum-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/registrum-co-uk/json-ld/registrum-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/registrum-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/registrum-co-uk/vocabulary/registrum-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/registrum-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/registrum-co-uk/data-model/registrum-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/registrum-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/registrum-co-uk/errors/registrum-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/registrum-co-uk-problem-types.yml
- group: build
  href: https://artifacts.apis.io/registrum-co-uk/mcp/registrum-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/registrum-co-uk-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/registrum-co-uk/packages/registrum-co-uk-packages.yml
  title: ''
  type: SDKs
  url: packages/registrum-co-uk-packages.yml
- group: build
  href: https://artifacts.apis.io/registrum-co-uk/packages/registrum-co-uk-packages.yml
  title: ''
  type: Packages
  url: packages/registrum-co-uk-packages.yml
- group: agent
  href: https://artifacts.apis.io/registrum-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/security/registrum-co-uk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/registrum-co-uk-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/registrum-co-uk/conformance/registrum-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/registrum-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/registrum-co-uk/llms/registrum-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/registrum-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/well-known/registrum-co-uk-staging-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/registrum-co-uk-staging-security.txt
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/well-known/registrum-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/registrum-co-uk-security.txt
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/well-known/registrum-co-uk-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/registrum-co-uk-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/well-known/registrum-co-uk-eccta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/registrum-co-uk-eccta-security.txt
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/well-known/registrum-co-uk-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/registrum-co-uk-api-security.txt
- group: agent
  href: https://artifacts.apis.io/registrum-co-uk/well-known/registrum-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/registrum-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/registrum-co-uk/hosts/registrum-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/registrum-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/registrum-co-uk/vendors/registrum-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/registrum-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://registrum.co.uk/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://registrum.co.uk/privacy
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/security/registrum-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/registrum-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/registrum-co-uk/security/registrum-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/registrum-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://registrum.co.uk/
- group: other
  title: ''
  type: APIsJSON
  url: https://registrum.co.uk/apis.json
- group: start
  title: ''
  type: Quickstart
  url: https://registrum.co.uk/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RegistrumUK
- group: docs
  title: ''
  type: Documentation
  url: https://api.registrum.co.uk/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.registrum.co.uk/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://registrum.co.uk/guides/how-to-get-a-companies-house-api-key
- group: operate
  title: ''
  type: Support
  url: https://registrum.co.uk/report
- group: company
  title: ''
  type: Blog
  url: https://registrum.co.uk/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://registrum.co.uk/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://registrum.co.uk/#get-key
- group: commercial
  href: https://artifacts.apis.io/registrum-co-uk/terms/registrum-co-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/registrum-co-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/registrum-co-uk/privacy/registrum-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/registrum-co-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/registrum-co-uk/eligibility/registrum-co-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/registrum-co-uk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/registrum-co-uk/data-license/registrum-co-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/registrum-co-uk-data-license.yml
created: '2026-10-31'
description: 'Registrum provides UK Companies House data as clean JSON: enriched company profiles, financials parsed from iXBRL accounts, directors and director networks, PSC beneficial-ownership chains, and ECCTA identity-verification status. It caches upstream calls so users never manage a Companies House API key or its rate limit. Access is by X-API-Key with a free tier and paid Web, Pro and Enterprise plans, and the same data is available through a keyless hosted MCP server.'
image: https://registrum.co.uk/brand/icon-512.png
json_schemas:
- name: BatchJobStatus
  property_count: 9
  slug: registrum-co-uk-batch-job-status
- name: BundleEnvelope
  property_count: 8
  slug: registrum-co-uk-bundle-envelope
- name: EnrichEnvelope
  property_count: 8
  slug: registrum-co-uk-enrich-envelope
- name: FinancialsEnvelope
  property_count: 8
  slug: registrum-co-uk-financials-envelope
- name: PSCChainEnvelope
  property_count: 8
  slug: registrum-co-uk-pscchain-envelope
- name: WebhookEnvelope
  property_count: 8
  slug: registrum-co-uk-webhook-envelope
jsonld:
- class_count: 72
  name: Registrum Co Uk Context
  property_count: 268
  slug: registrum-co-uk-context
layout: provider
mcp_servers:
- description: Remote MCP server at registrum.co.uk over streamable HTTP; 11 tools listed.
  name: Registrum MCP server
  slug: registrum-mcp-server
modified: '2026-12-03'
name: Registrum
nav: Providers
network: true
overview: 'Registrum publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Companies House, Financial Data, JSON:API, United Kingdom, and Business Intelligence.


  The Registrum catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Registrum''s developer surface includes quickstart, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Registrum Plans Pricing
  plan_count: 5
  slug: registrum-co-uk-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 13
  name: Registrum Rate Limits
  slug: registrum-co-uk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Registrum API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 5
  slug: registrum-co-uk-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.96
  coverage:
    artifact_dirs: 38
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 64.9
    contract_governance: 22.0
    contract_quality: 80.8
    developer_ergonomics: 43.6
    discoverability: 91.7
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/registrum-co-uk/registrum-co-uk-2026-11-03T142123.png
security:
- kind: authentication
  name: Registrum Authentication
  slug: registrum-co-uk-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Registrum Domain Security
  slug: registrum-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Registrum Vulnerability Disclosure
  slug: registrum-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: company-due-diligence
  slug: registrum-co-uk-company-due-diligence
  url: https://artifacts.apis.io/registrum-co-uk/skills/registrum-co-uk-company-due-diligence.md
slug: registrum-co-uk
tags:
- Companies House
- Financial Data
- JSON:API
- United Kingdom
- Business Intelligence
website: https://registrum.co.uk/
---
