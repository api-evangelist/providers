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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Offenders.io Agentic Access
  operation_count: 1
  slug: offenders-io-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.offenders.io
  baseurl_source: declared
  description: The Search API from Offenders.io — 1 operation(s) for search.
  name: Offenders.io Search API
  slug: offenders-io-search-api
artifact_total: 12
collections:
- collection_type: open
  name: Offenders.io Search API
  slug: open-offenders-io-search-api
- collection_type: open
  name: Offenders.io API
  slug: open-offenders-io
common:
- group: other
  href: https://artifacts.apis.io/offenders-io/capabilities/offenders-io-capability-edges.yml
  title: Offenders.io Business Capability Map
  type: CapabilityMap
  url: capabilities/offenders-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/offenders-io/plans/offenders-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offenders-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/offenders-io/rate-limits/offenders-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/offenders-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/offenders-io/finops/offenders-io-finops.yml
  title: ''
  type: FinOps
  url: finops/offenders-io-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://offenders.io/press/
- group: agent
  href: https://artifacts.apis.io/offenders-io/agentic-access/offenders-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/offenders-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/offenders-io/security/offenders-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/offenders-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/offenders-io/security/offenders-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offenders-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/offenders-io/authentication/offenders-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/offenders-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://offenders.io/
- group: build
  title: ''
  type: Integrations
  url: https://offenders.io/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://offenders.io/llms.txt
- group: other
  href: https://artifacts.apis.io/offenders-io/compliance/offenders-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/offenders-io-compliance.yml
created: '2024-11-13'
description: Offenders.io is a technology company that specializes in providing innovative solutions for managing and monitoring offender populations. Their platform utilizes advanced data analytics and artificial intelligence to track and analyze the behavior of individuals who have been convicted of crimes. Offenders.io operates an industry-leading database of National Registered Sex Offenders for the United States, offering criteria-based search, facial recognition, and batch processing.
finops:
- has_sources: false
  method: generated
  name: Offenders.io Finops
  primary_unit: request
  service_category: API
  slug: offenders-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/offenders-io.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.offenders.io over HTTP; 6 tools listed.
  name: Offenders.io MCP Server
  slug: offenders-io
modified: '2026-10-06'
name: Offenders.io
nav: Providers
network: true
overview: 'Offenders.io publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search API. Tagged areas include Sex Offenders, Public Safety, and Criminal Records.


  The Offenders.io catalog on APIs.io includes 1 Spectral governance ruleset.


  Offenders.io''s developer surface includes engineering blog, authentication, and 11 more developer resources.'
plans:
- name: Offenders.io Plans Pricing
  plan_count: 3
  slug: offenders-io-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Offenders.io Rate Limits
  slug: offenders-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Offenders.io API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: offenders-io-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 30.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 7.1
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/offenders-io/offenders-io-2026-06-20T190627.png
security:
- kind: authentication
  name: Offenders.io Authentication
  slug: offenders-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Offenders.io Domain Security
  slug: offenders-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Offenders.io Trust Center
  slug: offenders-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR
slug: offenders-io
tags:
- Sex Offenders
- Public Safety
- Criminal Records
website: https://offenders.io/
---
