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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Datao provides AI‑powered monitoring of public procurement opportunities in Morocco via a web platform.
  name: Datao API
  slug: datao-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/datao-ma/llms/datao-ma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datao-ma-llms.txt
- group: other
  href: https://artifacts.apis.io/datao-ma/hosts/datao-ma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datao-ma-hosts.yml
- group: other
  href: https://artifacts.apis.io/datao-ma/vendors/datao-ma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datao-ma-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.datao.ma/auth/signup
- group: docs
  title: ''
  type: Documentation
  url: https://datao.ma/blog/guides/
- group: auth
  href: https://artifacts.apis.io/datao-ma/security/datao-ma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datao-ma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datao.ma/
- group: company
  title: ''
  type: Blog
  url: https://datao.ma/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datao.ma/cgu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datao.ma/politique-de-confidentialite/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://datao.ma/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-05'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found despite probing common spec URLs and the guides page.
  evidence:
  - status: 200
    url: https://datao.ma/blog/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: Datao provides AI‑powered monitoring of public procurement opportunities in Morocco. Their platform scans official tender publications, extracts key details, and alerts users to relevant contracts, helping businesses save time and increase win rates. Features include customizable alerts, a Claude‑integrated assistant for summarizing tenders, and a dashboard for tracking opportunities across sectors.
image: https://datao.ma/og-image.jpg
layout: provider
modified: '2026-11-05'
name: Datao
nav: Providers
network: true
overview: 'Datao is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Procurement, Morocco, Public Data, and Software-as-a-Service.


  Datao''s developer surface includes signup flow, documentation, engineering blog, and 8 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 15.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.06
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - morocco
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Datao Domain Security
  slug: datao-ma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: datao-ma
tags:
- Artificial Intelligence
- Procurement
- Morocco
- Public Data
- Software-as-a-Service
- Company
website: https://datao.ma/
---
