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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Flinks Agentic Access
  operation_count: 34
  slug: flinks-agentic-access
  summary_line: 34 operations · 8 acting
api_count: 1
apis:
- baseURL: https://{instance}-api.private.fin.ag/v3/{customerId}/BankingServices
  baseurl_source: declared
  description: The Connect API from Flinks — 5 operation(s) for connect.
  name: Flinks Connect API
  slug: flinks-connect-api
- baseURL: https://{instance}-api.private.fin.ag/v3/{customerId}/BankingServices
  baseurl_source: declared
  description: The Enrich API from Flinks — 1 operation(s) for enrich.
  name: Flinks Enrich API
  slug: flinks-enrich-api
- baseURL: https://{instance}-api.private.fin.ag/v3/{customerId}/BankingServices
  baseurl_source: declared
  description: Endpoints for generating authorization tokens and authenticating requests
  name: Flinks Authorization API
  slug: flinks-authorization-api
artifact_total: 20
collections:
- collection_type: open
  name: Flinks Authorize API
  slug: open-flinks-authorize-api
- collection_type: open
  name: Flinks Authorize Connect API
  slug: open-flinks-connect-api
- collection_type: open
  name: Flinks Authorize Enrich API
  slug: open-flinks-enrich-api
- collection_type: open
  name: Flinks Authorize Fraud API
  slug: open-flinks-fraud-api
- collection_type: open
  name: Flinks Authorize Identity API
  slug: open-flinks-identity-api
- collection_type: open
  name: Flinks Authorize Score API
  slug: open-flinks-score-api
- collection_type: open
  name: Flinks API
  slug: open-flinks
common:
- group: other
  href: https://artifacts.apis.io/flinks/capabilities/flinks-capability-edges.yml
  title: Flinks Business Capability Map
  type: CapabilityMap
  url: capabilities/flinks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flinks/agentic-access/flinks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flinks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flinks/security/flinks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flinks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flinks/security/flinks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flinks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flinks/security/flinks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flinks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flinks/authentication/flinks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flinks-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flinks
- group: company
  title: ''
  type: Website
  url: https://flinks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flinks.com/
- group: commercial
  href: https://artifacts.apis.io/flinks/plans/flinks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flinks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flinks/rate-limits/flinks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flinks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flinks/finops/flinks-finops.yml
  title: ''
  type: FinOps
  url: finops/flinks-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://flinks.com/blog/
- group: other
  href: https://artifacts.apis.io/flinks/compliance/flinks-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flinks-compliance.yml
created: '2026-07-01'
description: Flinks is a Canadian financial data platform (owned by National Bank of Canada) that lets businesses connect to consumer and business bank accounts to aggregate account, transaction, and statement data, verify identity, and derive income, credit-risk, and fraud analytics. Access begins with a Flinks Connect authentication session and a multi-step /Authorize (MFA) call, after which banking, enrichment, and analytics endpoints are invoked with the returned RequestId.
finops:
- has_sources: true
  method: generated
  name: Flinks Finops
  primary_unit: ''
  service_category: Financial Data and Analytics
  slug: flinks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flinks.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.flinks.com over HTTP; 3 tools listed.
  name: Flinks MCP Server
  slug: flinks
modified: '2026-07-01'
name: Flinks
nav: Providers
network: true
overview: 'Flinks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Connect API, Enrich API, and Authorization API. Tagged areas include Financial Data, Open Banking, Bank Aggregation, Fintech, and Canada.


  The Flinks catalog on APIs.io includes 1 Spectral governance ruleset.


  Flinks'' developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Flinks Plans Pricing
  plan_count: 2
  slug: flinks-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Flinks Rate Limits
  slug: flinks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Flinks API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 7
  slug: flinks-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 20.4
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 31.4
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flinks/flinks-2026-07-25T214800.png
security:
- kind: authentication
  name: Flinks Authentication
  slug: flinks-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Flinks Domain Security
  slug: flinks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flinks Vulnerability Disclosure
  slug: flinks-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Flinks Trust Center
  slug: flinks-trust-center
  summary_line: SOC 2, PCI DSS
slug: flinks
tags:
- Financial Data
- Open Banking
- Bank Aggregation
- Fintech
- Canada
website: https://flinks.com/
---
