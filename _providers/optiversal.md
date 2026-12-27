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
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Optiversal Agentic Access
  operation_count: 3
  slug: optiversal-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://custom-hostname.optiversal.com
  baseurl_source: declared
  description: The Data API from Optiversal, for data.
  name: Optiversal Data API
  slug: optiversal-data-api
- baseURL: https://custom-hostname.optiversal.com
  baseurl_source: declared
  description: The Links API from Optiversal, for links.
  name: Optiversal Links API
  slug: optiversal-links-api
- baseURL: https://custom-hostname.optiversal.com
  baseurl_source: declared
  description: The Pages API from Optiversal, for pages.
  name: Optiversal Pages API
  slug: optiversal-pages-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/optiversal/agentic-access/optiversal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optiversal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/optiversal/rules/optiversal-rules.yml
  title: ''
  type: Spectral
  url: rules/optiversal-rules.yml
- group: design
  href: https://artifacts.apis.io/optiversal/conventions/optiversal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optiversal-conventions.yml
- group: auth
  href: https://artifacts.apis.io/optiversal/authentication/optiversal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optiversal-authentication.yml
- group: design
  href: https://artifacts.apis.io/optiversal/errors/optiversal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/optiversal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/optiversal/conformance/optiversal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optiversal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/optiversal/llms/optiversal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optiversal-llms.txt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optiversal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://resources.optiversal.com/reference
- group: other
  href: https://artifacts.apis.io/optiversal/hosts/optiversal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optiversal-hosts.yml
- group: auth
  href: https://artifacts.apis.io/optiversal/security/optiversal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optiversal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optiversal.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.optiversal.com/resources
- group: start
  title: ''
  type: GettingStarted
  url: https://www.optiversal.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optiversal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optiversal.com/privacy
coverage:
  checked: '2026-12-18'
  detail: Docs are provided as markdown pages; no OpenAPI or other contract found.
  evidence:
  - status: 200
    url: https://resources.optiversal.com/llms.txt
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Optiversal provides AI‑powered search solutions for retail and e‑commerce brands, automatically generating landing pages and enriching product catalogs to capture hidden customer demand. Their platform scans shopper queries, identifies gaps in catalog language, and creates new content that improves organic traffic and revenue. Trusted by brands such as Best Buy, Sephora, L.L.Bean, and Sur La Table, Optiversal claims to deliver billions in incremental revenue through AI‑driven product discovery and optimization.
image: https://framerusercontent.com/assets/hQl3XqF0byiJ91J8CR02sU3Xvk.png
layout: provider
modified: '2026-12-17'
name: Optiversal
nav: Providers
network: true
overview: 'Optiversal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Data API, Links API, and Pages API. Tagged areas include Artificial Intelligence, Search, Retail, E-Commerce, and Product Enrichment.


  The Optiversal catalog on APIs.io includes 1 Spectral governance ruleset.


  Optiversal''s developer surface includes authentication, API reference, documentation, getting-started guide, and 12 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Optiversal API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: optiversal-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 37.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Optiversal Authentication
  slug: optiversal-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Optiversal Domain Security
  slug: optiversal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: optiversal
tags:
- Artificial Intelligence
- Search
- Retail
- E-Commerce
- Product Enrichment
- Company
website: https://www.optiversal.com
---
