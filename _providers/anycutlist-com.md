---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: AnyCutlist Agentic Access
  operation_count: 42
  slug: anycutlist-com-agentic-access
  summary_line: 42 operations · 23 acting
api_count: 1
apis:
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Assembly Templates API from AnyCutlist — 3 operation(s) for assembly templates.
  name: AnyCutlist Assembly Templates API
  slug: anycutlist-com-assembly-templates-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Cutlists API from AnyCutlist — 5 operation(s) for cutlists.
  name: AnyCutlist Cutlists API
  slug: anycutlist-com-cutlists-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Exports API from AnyCutlist — 3 operation(s) for exports.
  name: AnyCutlist Exports API
  slug: anycutlist-com-exports-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Files API from AnyCutlist — 2 operation(s) for files.
  name: AnyCutlist Files API
  slug: anycutlist-com-files-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Materials API from AnyCutlist — 2 operation(s) for materials.
  name: AnyCutlist Materials API
  slug: anycutlist-com-materials-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Optimize API from AnyCutlist — 3 operation(s) for optimize.
  name: AnyCutlist Optimize API
  slug: anycutlist-com-optimize-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Optimize Jobs API from AnyCutlist — 2 operation(s) for optimize jobs.
  name: AnyCutlist Optimize Jobs API
  slug: anycutlist-com-optimize-jobs-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Parse API from AnyCutlist — 1 operation(s) for parse.
  name: AnyCutlist Parse API
  slug: anycutlist-com-parse-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Parse File API from AnyCutlist — 1 operation(s) for parse file.
  name: AnyCutlist Parse File API
  slug: anycutlist-com-parse-file-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Parse Jobs API from AnyCutlist — 2 operation(s) for parse jobs.
  name: AnyCutlist Parse Jobs API
  slug: anycutlist-com-parse-jobs-api
- baseURL: https://www.anycutlist.com/api/v1
  baseurl_source: declared
  description: The Parse Text API from AnyCutlist — 1 operation(s) for parse text.
  name: AnyCutlist Parse Text API
  slug: anycutlist-com-parse-text-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/anycutlist-com/capabilities/anycutlist-com-capability-edges.yml
  title: AnyCutlist Business Capability Map
  type: CapabilityMap
  url: capabilities/anycutlist-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/anycutlist-com/agentic-access/anycutlist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anycutlist-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/anycutlist-com/plans/anycutlist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anycutlist-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anycutlist-com/rules/anycutlist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/anycutlist-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/anycutlist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/anycutlist-com/security/anycutlist-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/anycutlist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anycutlist-com/authentication/anycutlist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anycutlist-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/anycutlist-com/errors/anycutlist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anycutlist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anycutlist-com/conformance/anycutlist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anycutlist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anycutlist-com/llms/anycutlist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anycutlist-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/anycutlist-com/well-known/anycutlist-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anycutlist-com-security.txt
- group: auth
  href: https://artifacts.apis.io/anycutlist-com/well-known/anycutlist-com-anycutlist-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anycutlist-com-anycutlist-security.txt
- group: agent
  href: https://artifacts.apis.io/anycutlist-com/well-known/anycutlist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anycutlist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/anycutlist-com/hosts/anycutlist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anycutlist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/anycutlist-com/vendors/anycutlist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anycutlist-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.anycutlist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anycutlist.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anycutlist.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.anycutlist.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.anycutlist.com/blog
- group: auth
  href: https://artifacts.apis.io/anycutlist-com/security/anycutlist-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/anycutlist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/anycutlist-com/security/anycutlist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anycutlist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anycutlist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.anycutlist.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.anycutlist.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.anycutlist.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.anycutlist.com/docs
- group: operate
  title: ''
  type: Support
  url: mailto:admin@positivesocialdigital.com
- group: commercial
  href: https://artifacts.apis.io/anycutlist-com/terms/anycutlist-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anycutlist-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anycutlist-com/privacy/anycutlist-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anycutlist-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/anycutlist-com/ai-preferences/anycutlist-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anycutlist-com-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://anycutlist.com/openapi.json
  - status: null
    url: https://www.anycutlist.com/openapi.json
  - status: 401
    url: https://www.anycutlist.com/api/mcp
  - status: 200
    url: https://anycutlist.com/
  reason: partner-login
  state: gated
created: '2026-11-01'
description: AnyCutlist provides AI-powered cutlist software for cut-and-edge shops and cabinet makers, built in Kenya. It converts handwritten, photo, PDF, Excel, and 3D model cutting lists into checked parts, priced quotes, and MaxCut-ready files. Features include OCR, edge-banding notation, sheet optimization, Zoho Books integration, and an MCP server for AI assistants.
finops:
- has_sources: true
  method: derived
  name: AnyCutlist Finops
  primary_unit: subscription
  service_category: ''
  slug: anycutlist-com-finops
  template: false
image: https://www.anycutlist.com/branding/icon-512.png
layout: provider
modified: '2026-11-01'
name: AnyCutlist
nav: Providers
network: true
overview: 'AnyCutlist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Assembly Templates API, Cutlists API, Exports API, and 8 more. Tagged areas include Artificial Intelligence, Manufacturing, Cutlist, Kenya, and Software.


  The AnyCutlist catalog on APIs.io includes 1 Spectral governance ruleset.


  AnyCutlist''s developer surface includes authentication, pricing, engineering blog, documentation, API reference, getting-started guide, support, and 24 more developer resources.'
plans:
- name: AnyCutlist Plans Pricing
  plan_count: 4
  slug: anycutlist-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: AnyCutlist Rate Limits
  slug: anycutlist-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: AnyCutlist API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: anycutlist-com-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.47
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 62.1
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/anycutlist-com/anycutlist-com-2026-12-08T192339.png
security:
- kind: authentication
  name: AnyCutlist Authentication
  slug: anycutlist-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AnyCutlist Domain Security
  slug: anycutlist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AnyCutlist Vulnerability Disclosure
  slug: anycutlist-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: parse-text
  slug: anycutlist-com-parse-text-skill
  url: https://artifacts.apis.io/anycutlist-com/skills/anycutlist-com-parse-text-skill.md
slug: anycutlist-com
tags:
- Artificial Intelligence
- Manufacturing
- Cutlist
- Kenya
- Software
website: https://anycutlist.com/
---
