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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
  score: 17.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Machine-readable API providing tools list and healthcare job data via JSON-RPC.
  name: CareJobs.Now MCP API
  slug: carejobs-now-mcp-api
- baseURL: https://api.carejobs.now
  baseurl_source: declared
  description: The Pay API from CareJobs.Now — 1 operation(s) for pay.
  name: CareJobs.Now Pay API
  slug: carejobs-now-pay-api
- baseURL: https://api.carejobs.now
  baseurl_source: declared
  description: The Roles API from CareJobs.Now — 1 operation(s) for roles.
  name: CareJobs.Now Roles API
  slug: carejobs-now-roles-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/carejobs-now/rules/carejobs-now-rules.yml
  title: ''
  type: Spectral
  url: rules/carejobs-now-rules.yml
- group: design
  href: https://artifacts.apis.io/carejobs-now/conformance/carejobs-now-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carejobs-now-conformance.yml
- group: agent
  href: https://artifacts.apis.io/carejobs-now/llms/carejobs-now-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carejobs-now-llms.txt
- group: other
  href: https://artifacts.apis.io/carejobs-now/hosts/carejobs-now-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carejobs-now-hosts.yml
- group: other
  href: https://artifacts.apis.io/carejobs-now/vendors/carejobs-now-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carejobs-now-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://carejobs.now/occupations/registered-nurse
- group: start
  title: ''
  type: GettingStarted
  url: https://carejobs.now/learn/how-hospital-hiring-works
- group: auth
  href: https://artifacts.apis.io/carejobs-now/security/carejobs-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carejobs-now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carejobs.now
- group: docs
  title: ''
  type: Documentation
  url: https://carejobs.now/data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carejobs.now/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carejobs.now/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/carejobs-now/terms/carejobs-now-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carejobs-now-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carejobs-now/privacy/carejobs-now-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carejobs-now-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carejobs-now/eligibility/carejobs-now-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carejobs-now-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carejobs-now/ai-preferences/carejobs-now-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carejobs-now-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carejobs-now/data-license/carejobs-now-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carejobs-now-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://carejobs.now/api/mcp
  - status: 200
    url: https://carejobs.now
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: CareJobs.Now aggregates US healthcare job listings and posted pay rates from over 258 employers, providing open datasets of hourly wages, job types, and employer information. Users can browse jobs, explore pay research, and download JSON/CSV files without authentication. The platform aims to increase transparency in healthcare compensation and simplify job search for nurses, CNAs, therapists, and other care professionals.
image: https://carejobs.now/opengraph-image
layout: provider
modified: '2026-10-15'
name: CareJobs.Now
nav: Providers
network: true
overview: 'CareJobs.Now is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Pay API, Roles API, and 1 more. Tagged areas include Healthcare, Job, Data, Transparency, and US.


  The CareJobs.Now catalog on APIs.io includes 1 Spectral governance ruleset.


  CareJobs.Now''s developer surface includes signup flow, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: CareJobs.Now API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: carejobs-now-rules
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 25.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 11.7
    developer_ergonomics: 20.9
    discoverability: 78.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/carejobs-now/carejobs-now-2026-11-03T123329.png
security:
- kind: domain-security
  name: CareJobs.Now Domain Security
  slug: carejobs-now-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carejobs-now
tags:
- Healthcare
- Job
- Data
- Transparency
- US
website: https://carejobs.now
---
