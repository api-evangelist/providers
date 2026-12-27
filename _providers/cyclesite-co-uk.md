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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Cyclesite Agentic Access
  operation_count: 16
  slug: cyclesite-co-uk-agentic-access
  summary_line: 16 operations · 2 acting
api_count: 1
apis:
- description: Public API for Cyclesite – used bicycle marketplace, no authentication required.
  name: Cyclesite Public API
  slug: cyclesite-public-api
- baseURL: https://www.cyclesite.co.uk
  baseurl_source: declared
  description: The MCP API API from Cyclesite — 16 operation(s) for mcp api.
  name: Cyclesite MCP API
  slug: cyclesite-co-uk-mcp-api-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/cyclesite-co-uk/capabilities/cyclesite-co-uk-capability-edges.yml
  title: Cyclesite Business Capability Map
  type: CapabilityMap
  url: capabilities/cyclesite-co-uk-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cyclesite.co.uk/security-policy
- group: agent
  href: https://artifacts.apis.io/cyclesite-co-uk/agentic-access/cyclesite-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyclesite-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cyclesite-co-uk/rules/cyclesite-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/cyclesite-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/cyclesite-co-uk/vocabulary/cyclesite-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cyclesite-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cyclesite-co-uk/errors/cyclesite-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cyclesite-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cyclesite-co-uk/conformance/cyclesite-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cyclesite-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cyclesite-co-uk/llms/cyclesite-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cyclesite-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/cyclesite-co-uk/well-known/cyclesite-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyclesite-co-uk-security.txt
- group: auth
  href: https://artifacts.apis.io/cyclesite-co-uk/well-known/cyclesite-co-uk-cyclesite-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyclesite-co-uk-cyclesite-security.txt
- group: auth
  href: https://artifacts.apis.io/cyclesite-co-uk/well-known/cyclesite-co-uk-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyclesite-co-uk-api-security.txt
- group: agent
  href: https://artifacts.apis.io/cyclesite-co-uk/well-known/cyclesite-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyclesite-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyclesite-co-uk/hosts/cyclesite-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyclesite-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/cyclesite-co-uk/vendors/cyclesite-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyclesite-co-uk-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.cyclesite.co.uk/trust
- group: operate
  title: ''
  type: Support
  url: https://www.cyclesite.co.uk/help
- group: operate
  title: ''
  type: Roadmap
  url: https://www.cyclesite.co.uk/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://www.cyclesite.co.uk/press/embeds
- group: start
  title: ''
  type: Login
  url: https://www.cyclesite.co.uk/auth/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.cyclesite.co.uk/developers
- group: company
  title: ''
  type: Blog
  url: https://www.cyclesite.co.uk/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.cyclesite.co.uk/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/cyclesite-co-uk/security/cyclesite-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cyclesite-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cyclesite-co-uk/security/cyclesite-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyclesite-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cyclesite.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cyclesite.co.uk/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cyclesite.co.uk/sell-your-bike
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cyclesite.co.uk/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cyclesite.co.uk/legal/privacy
created: '2026-11-04'
description: Cyclesite is the UK’s bike‑only online marketplace, founded in 2025, that connects private sellers and bike shops with buyers of used bicycles. It offers free frame‑number checks against a stolen‑bike registry, AI‑assisted valuations based on real UK market data, and a suite of tools for safe buying and selling. Operated by TPSTORES LIMITED, the platform emphasizes trust, safety, and community, providing guides, forums, and a feedback channel for cyclists across the UK.
image: https://www.cyclesite.co.uk/og-image.png
layout: provider
modified: '2026-11-04'
name: Cyclesite
nav: Providers
network: true
overview: 'Cyclesite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including MCP API, and 1 more. Tagged areas include Bike Marketplace, Used Bikes, United Kingdom, Marketplace, and Community.


  The Cyclesite catalog on APIs.io includes 1 Spectral governance ruleset.


  Cyclesite''s developer surface includes support, engineering blog, API reference, documentation, pricing, and 24 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Cyclesite API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: cyclesite-co-uk-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.48
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 32.6
    discoverability: 85.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Cyclesite Domain Security
  slug: cyclesite-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cyclesite Vulnerability Disclosure
  slug: cyclesite-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cyclesite-co-uk
tags:
- Bike Marketplace
- Used Bikes
- United Kingdom
- Marketplace
- Community
website: https://cyclesite.co.uk/
---
