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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GHGSat provides satellite-based greenhouse gas monitoring services; the public website offers information but no machine‑readable API specification.
  name: GHGSat API
  slug: ghgsat-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ghgsat.com/
- group: design
  href: https://artifacts.apis.io/ghgsat/conformance/ghgsat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ghgsat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ghgsat/well-known/ghgsat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ghgsat-well-known.yml
- group: other
  href: https://artifacts.apis.io/ghgsat/hosts/ghgsat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ghgsat-hosts.yml
- group: other
  href: https://artifacts.apis.io/ghgsat/vendors/ghgsat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ghgsat-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.ghgsat.com/sign-up-newsletter/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GHGSat
- group: auth
  href: https://artifacts.apis.io/ghgsat/security/ghgsat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ghgsat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ghgsat/security/ghgsat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ghgsat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ghgsat.com
- group: company
  title: ''
  type: Blog
  url: https://www.ghgsat.com/category/blog/
- group: operate
  title: ''
  type: PressRelease
  url: https://www.ghgsat.com/category/ghgsat-press-releases/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ghgsat.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ghgsat.com/terms-and-conditions/
coverage:
  checked: '2026-12-02'
  detail: The provider's website and docs are publicly accessible but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://www.ghgsat.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: GHGSat provides independent, site‑level methane and carbon‑dioxide emissions data using a purpose‑built satellite constellation and airborne sensors. The company supplies high‑resolution measurements and analytics to operators in oil and gas, landfills, mining, agriculture, as well as to governments and financial institutions for regulatory compliance, ESG reporting, and emissions management decisions.
image: https://www.ghgsat.com/wp-content/uploads/2026/03/ghgsat-earth-satellites-hero-hq-1024x512.jpg
layout: provider
modified: '2026-12-02'
name: GHGSat
nav: Providers
network: true
overview: 'GHGSat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite Emissions Monitoring, Airborne Emissions Monitoring, Methane Monitoring, Greenhouse Gas Analytics, and Oil and Gas.


  GHGSat''s developer surface includes signup flow, engineering blog, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 13.3
      score: 26.7
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.07
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ghgsat/ghgsat-2026-12-08T212300.png
security:
- kind: domain-security
  name: GHGSat Domain Security
  slug: ghgsat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: GHGSat Trust Center
  slug: ghgsat-trust-center
  summary_line: SOC 2, ISO 27001
slug: ghgsat
tags:
- Satellite Emissions Monitoring
- Airborne Emissions Monitoring
- Methane Monitoring
- Greenhouse Gas Analytics
- Oil and Gas
- Government
- Finance
- Agriculture
website: https://www.ghgsat.com
---
