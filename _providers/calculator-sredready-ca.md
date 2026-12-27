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
  name: SredReady SR&ED Tax Credit API Agentic Access
  operation_count: 2
  slug: calculator-sredready-ca-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://calculator.sredready.ca
  baseurl_source: declared
  description: The Estimate API from SredReady SR&ED Tax Credit API — 1 operation(s) for estimate.
  name: SredReady SR&ED Tax Credit API Estimate API
  slug: calculator-sredready-ca-estimate-api
- baseURL: https://calculator.sredready.ca
  baseurl_source: declared
  description: The Rules API from SredReady SR&ED Tax Credit API — 1 operation(s) for rules.
  name: SredReady SR&ED Tax Credit API Rules API
  slug: calculator-sredready-ca-rules-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/calculator-sredready-ca/capabilities/calculator-sredready-ca-capability-edges.yml
  title: SredReady SR&ED Tax Credit API Business Capability Map
  type: CapabilityMap
  url: capabilities/calculator-sredready-ca-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/calculator-sredready-ca/agentic-access/calculator-sredready-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calculator-sredready-ca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/calculator-sredready-ca/rules/calculator-sredready-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/calculator-sredready-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/calculator-sredready-ca/errors/calculator-sredready-ca-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/calculator-sredready-ca-problem-types.yml
- group: design
  href: https://artifacts.apis.io/calculator-sredready-ca/conformance/calculator-sredready-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calculator-sredready-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/calculator-sredready-ca/llms/calculator-sredready-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calculator-sredready-ca-llms.txt
- group: other
  href: https://artifacts.apis.io/calculator-sredready-ca/hosts/calculator-sredready-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calculator-sredready-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/calculator-sredready-ca/vendors/calculator-sredready-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calculator-sredready-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/calculator-sredready-ca/security/calculator-sredready-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calculator-sredready-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calculator.sredready.ca/developers
- group: docs
  title: ''
  type: Documentation
  url: https://calculator.sredready.ca/developers
- group: docs
  title: ''
  type: APIReference
  url: https://calculator.sredready.ca/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calculator.sredready.ca/terms
created: '2026-11-22'
description: SredReady provides a free, no‑key JSON API that estimates Canadian SR&ED tax credits for businesses. It offers endpoints to calculate credit amounts based on salaries, ownership share, province and year, and to retrieve the current tax rates and limits with source references. The service is openly accessible via HTTPS GET requests and includes detailed assumptions and source links to Canadian tax authority documentation.
layout: provider
modified: '2026-11-22'
name: SredReady SR&ED Tax Credit API
nav: Providers
network: true
overview: 'SredReady SR&ED Tax Credit API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Estimate API and Rules API. Tagged areas include Finance, Tax, Canada, and SR&ED.


  The SredReady SR&ED Tax Credit API catalog on APIs.io includes 1 Spectral governance ruleset.


  SredReady SR&ED Tax Credit API''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: SredReady SR&ED Tax Credit API API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: calculator-sredready-ca-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 27.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/calculator-sredready-ca/calculator-sredready-ca-2026-12-08T195159.png
security:
- kind: domain-security
  name: SredReady SR&ED Tax Credit API Domain Security
  slug: calculator-sredready-ca-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: calculator-sredready-ca
tags:
- Finance
- Tax
- Canada
- SR&ED
website: https://calculator.sredready.ca/developers
---
