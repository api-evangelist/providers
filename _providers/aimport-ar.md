---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AImport provides import services via its platform, offering import statistics, tariffs, and AI‑driven insights.
  name: AImport API
  slug: aimport-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/aimport-ar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/aimport-ar/security/aimport-ar-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aimport-ar-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/aimport-ar/llms/aimport-ar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimport-ar-llms.txt
- group: auth
  href: https://artifacts.apis.io/aimport-ar/well-known/aimport-ar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aimport-ar-security.txt
- group: agent
  href: https://artifacts.apis.io/aimport-ar/well-known/aimport-ar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimport-ar-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimport-ar/hosts/aimport-ar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aimport-ar-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimport-ar/vendors/aimport-ar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aimport-ar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimport.ar/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimport.ar/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://aimport.ar/en/press
- group: auth
  href: https://artifacts.apis.io/aimport-ar/security/aimport-ar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aimport-ar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aimport-ar/security/aimport-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimport-ar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimport.ar/
- group: commercial
  title: ''
  type: Pricing
  url: https://aimport.ar/
- group: commercial
  href: https://artifacts.apis.io/aimport-ar/terms/aimport-ar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aimport-ar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aimport-ar/privacy/aimport-ar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aimport-ar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aimport-ar/eligibility/aimport-ar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aimport-ar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aimport-ar/ai-preferences/aimport-ar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aimport-ar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aimport-ar/data-license/aimport-ar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aimport-ar-data-license.yml
- group: operate
  title: ''
  type: Support
  url: https://aimport.ar/contact
- group: agent
  title: ''
  type: MCPServer
  url: https://aimport.ar/mcp
- group: other
  title: ''
  type: APICatalog
  url: https://aimport.ar/.well-known/api-catalog
- group: other
  title: ''
  type: APIsJSON
  url: https://aimport.ar/apis.json
- group: agent
  title: ''
  type: X-AgenticAccessContract
  url: https://aimport.ar/agentic-access.json
- group: auth
  title: ''
  type: X-OAuthProtectedResource
  url: https://aimport.ar/.well-known/oauth-protected-resource
coverage:
  checked: '2026-11-11'
  detail: The provider's website returns HTML pages without a machine‑readable OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://aimport.ar/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AImport provides Argentine import intelligence, offering data on imports, tariffs, and product origins. The platform aggregates customs data, presenting dashboards, radar views, and AI‑driven insights for businesses and developers. Users can explore import statistics, connect their systems via ImportConnect, and query the data through AI assistants like ImportBrain. The service is in beta, delivering free access to import data and upcoming paid plans.
image: https://aimport.ar/brand/logo-og-2.png
layout: provider
mcp_servers:
- description: ''
  name: AImport MCP Server
  slug: mcp
modified: '2026-11-11'
name: AImport
nav: Providers
network: true
overview: 'AImport is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Import, Argentina, Artificial Intelligence, and Analytics.


  AImport''s developer surface includes pricing, support, and 23 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aimport-ar/aimport-ar-2026-12-08T092211.png
security:
- kind: domain-security
  name: AImport Domain Security
  slug: aimport-ar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AImport Vulnerability Disclosure
  slug: aimport-ar-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aimport-ar
tags:
- Data
- Import
- Argentina
- Artificial Intelligence
- Analytics
website: https://aimport.ar/
---
