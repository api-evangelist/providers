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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FindingLeads provides an API for lead management and automation.
  name: FindingLeads API
  slug: findingleads-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/findingleads-com/llms/findingleads-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findingleads-com-llms.txt
- group: other
  href: https://artifacts.apis.io/findingleads-com/a2a/findingleads-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/findingleads-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/findingleads-com/well-known/findingleads-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findingleads-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findingleads-com/hosts/findingleads-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findingleads-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findingleads-com/vendors/findingleads-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findingleads-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findingleads.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findingleads.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://findingleads.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://findingleads.com/local-setup
- group: auth
  href: https://artifacts.apis.io/findingleads-com/security/findingleads-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findingleads-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findingleads.com/
coverage:
  checked: '2026-11-08'
  detail: The provider's documentation pages are public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://findingleads.com/get-started
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FindingLeads is an AI-powered lead desk for home‑service professionals across the United States. It captures missed calls, texts leads back within 30 seconds, and follows up until they book, helping contractors secure more jobs and grow their businesses. The platform also offers review generation, appointment automation, and marketing tools to keep pipelines full.
image: https://findingleads.com/opengraph-image?5740a3411d7c7244
layout: provider
modified: '2026-11-08'
name: FindingLeads
nav: Providers
network: true
overview: 'FindingLeads is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Home Services, Lead Generation, Artificial Intelligence, Software-as-a-Service, and United States.


  FindingLeads'' developer surface includes getting-started guide and 10 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FindingLeads Domain Security
  slug: findingleads-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findingleads-com
tags:
- Home Services
- Lead Generation
- Artificial Intelligence
- Software-as-a-Service
- United States
website: https://findingleads.com/
---
