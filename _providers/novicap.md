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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.novicap.com/v1
  baseurl_source: declared
  description: Confirming (reverse factoring) invoices and payment instructions.
  name: Novicap Confirming Standard API
  slug: novicap-confirming-standard-api
- baseURL: https://api.novicap.com/v1
  baseurl_source: declared
  description: Dynamic discounting suppliers, invoices, payment instructions and adjustments.
  name: Novicap Dynamic Discounting API
  slug: novicap-dynamic-discounting-api
artifact_total: 10
collections:
- collection_type: open
  name: Novicap Confirming Standard API
  slug: open-novicap-confirming-standard-api
- collection_type: open
  name: Novicap Confirming Standard Dynamic Discounting API
  slug: open-novicap-dynamic-discounting-api
common:
- group: auth
  href: https://artifacts.apis.io/novicap/security/novicap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novicap-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://novicap.com/feed/
- group: other
  href: https://artifacts.apis.io/novicap/overlays/novicap-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/novicap-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://novicap.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.novicap.com/
- group: company
  title: ''
  type: Blog
  url: https://novicap.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.novicap.com/users/sign_in
- group: operate
  title: ''
  type: Support
  url: mailto:support@novicap.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novicap.com/aviso-legal/
- group: auth
  href: https://artifacts.apis.io/novicap/authentication/novicap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novicap-authentication.yml
- group: design
  href: https://artifacts.apis.io/novicap/conventions/novicap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/novicap-conventions.yml
- group: design
  href: https://artifacts.apis.io/novicap/errors/novicap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/novicap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/novicap/lifecycle/novicap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/novicap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/novicap/data-model/novicap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novicap-data-model.yml
- group: design
  href: https://artifacts.apis.io/novicap/conformance/novicap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novicap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/novicap/mcp/novicap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/novicap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/novicap/llms/novicap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/novicap-llms.txt
- group: agent
  href: https://artifacts.apis.io/novicap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/novicap/well-known/novicap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novicap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/novicap/well-known/novicap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/novicap-security.txt
- group: auth
  href: https://artifacts.apis.io/novicap/security/novicap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/novicap-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://novicap.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/novicap/terms/novicap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/novicap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/novicap/eligibility/novicap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/novicap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/novicap/data-license/novicap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/novicap-data-license.yml
created: '2026-07-17'
description: 'Novicap is a Spanish working-capital and supply-chain-finance fintech that helps companies optimize their circulating capital. Its REST API (base URL https://api.novicap.com/v1) lets partners programmatically register suppliers, submit and manage invoices, and create payment instructions and adjustments across two products: Dynamic Discounting and Confirming Standard (reverse factoring). The API uses Bearer API-key authentication with a required product_id scope, JSON payloads, and URI-path versioning, and is documented in a public developer reference. Novicap is backed by Partech and Techstars.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novicap.png
layout: provider
modified: '2026-10-06'
name: Novicap
nav: Providers
network: true
overview: 'Novicap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Confirming Standard API and Dynamic Discounting API. Tagged areas include Company, Financial Services, Fintech, Working Capital, and Invoice Finance.


  The Novicap catalog on APIs.io includes 1 Spectral governance ruleset.


  Novicap''s developer surface includes engineering blog, support, authentication, and 22 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Novicap API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: novicap-rules
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 15.1
      score: 26.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.32
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 14.1
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 29.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/novicap/novicap-2026-08-07T185613.png
security:
- kind: authentication
  name: Novicap Authentication
  slug: novicap-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Novicap Domain Security
  slug: novicap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Novicap Vulnerability Disclosure
  slug: novicap-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: Submit and reconcile confirming (reverse factoring) invoices
  slug: novicap-confirming-invoices
  url: https://artifacts.apis.io/novicap/skills/novicap-confirming-invoices.md
- name: Submit dynamic-discounting invoices and create a payment instruction
  slug: novicap-submit-and-fund-invoices
  url: https://artifacts.apis.io/novicap/skills/novicap-submit-and-fund-invoices.md
slug: novicap
tags:
- Company
- Financial Services
- Fintech
- Working Capital
- Invoice Finance
- Supply Chain Finance
- Dynamic Discounting
- Confirming
- Reverse Factoring
- Spain
website: https://novicap.com/
---
