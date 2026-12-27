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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bolivia Blue Agentic Access
  operation_count: 4
  slug: boliviablue-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://www.boliviablue.com
  baseurl_source: declared
  description: The Blue Rate API from Bolivia Blue, for blue rate.
  name: Bolivia Blue Blue Rate API
  slug: boliviablue-com-blue-rate-api
- baseURL: https://www.boliviablue.com
  baseurl_source: declared
  description: The Health API from Bolivia Blue, for health.
  name: Bolivia Blue Health API
  slug: boliviablue-com-health-api
- baseURL: https://www.boliviablue.com
  baseurl_source: declared
  description: The Historical Data.csv API from Bolivia Blue, for historical data.csv.
  name: Bolivia Blue Historical Data.csv API
  slug: boliviablue-com-historical-data-csv-api
- baseURL: https://www.boliviablue.com
  baseurl_source: declared
  description: The Historical Data.json API from Bolivia Blue, for historical data.json.
  name: Bolivia Blue Historical Data.json API
  slug: boliviablue-com-historical-data-json-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/boliviablue-com/agentic-access/boliviablue-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/boliviablue-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/boliviablue-com/rules/boliviablue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/boliviablue-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/boliviablue-com/security/boliviablue-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/boliviablue-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/boliviablue-com/errors/boliviablue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boliviablue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/boliviablue-com/conformance/boliviablue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boliviablue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boliviablue-com/llms/boliviablue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boliviablue-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/boliviablue-com/well-known/boliviablue-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boliviablue-com-security.txt
- group: agent
  href: https://artifacts.apis.io/boliviablue-com/well-known/boliviablue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boliviablue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/boliviablue-com/hosts/boliviablue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boliviablue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/boliviablue-com/vendors/boliviablue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boliviablue-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boliviablue.com/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boliviablue.com/politica-de-privacidad
- group: company
  title: ''
  type: Blog
  url: https://www.boliviablue.com/blog
- group: auth
  href: https://artifacts.apis.io/boliviablue-com/security/boliviablue-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boliviablue-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boliviablue-com/security/boliviablue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boliviablue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.boliviablue.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.boliviablue.com/api-docs?lang=en
created: '2026-12-12'
description: Bolivia Blue provides real‑time P2P exchange‑rate data for USDT/BOB in Bolivia, offering timestamped observations, historical CSV/JSON archives, and a methodology page describing limits and field definitions. The service includes a public API endpoint /api/blue-rate delivering JSON rate data, and supports developers with llms.txt guidance.
image: https://www.boliviablue.com/og-image.webp
layout: provider
modified: '2026-12-12'
name: Bolivia Blue
nav: Providers
network: true
overview: 'Bolivia Blue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Blue Rate API, Health API, Historical Data.csv API, and 1 more. Tagged areas include Finance, Exchange Rate, Cryptocurrency, Bolivia, and USDT.


  The Bolivia Blue catalog on APIs.io includes 1 Spectral governance ruleset.


  Bolivia Blue''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Bolivia Blue API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: boliviablue-com-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 42.0
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bolivia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Bolivia Blue Domain Security
  slug: boliviablue-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Bolivia Blue Vulnerability Disclosure
  slug: boliviablue-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: boliviablue-com
tags:
- Finance
- Exchange Rate
- Cryptocurrency
- Bolivia
- USDT
website: https://www.boliviablue.com
---
