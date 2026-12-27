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
  band: human-only
  dimensions:
    agent_card: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public job listings API accessed via the MCP connector, documented at https://sylvarajob.com/mcp/docs
  name: SylvaraJob MCP
  slug: sylvarajob-mcp
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://sylvarajob.com/legal/aviso-legal/
- group: design
  href: https://artifacts.apis.io/sylvarajob-com/conformance/sylvarajob-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sylvarajob-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sylvarajob-com/llms/sylvarajob-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sylvarajob-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sylvarajob-com/well-known/sylvarajob-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sylvarajob-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sylvarajob-com/well-known/sylvarajob-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sylvarajob-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sylvarajob-com/hosts/sylvarajob-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sylvarajob-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sylvarajob-com/security/sylvarajob-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sylvarajob-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sylvarajob-com/security/sylvarajob-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sylvarajob-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sylvarajob.com/
- group: docs
  title: ''
  type: Documentation
  url: https://sylvarajob.com/mcp/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sylvarajob.com/legal/privacidad/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sylvarajob.com/legal/terminos-empresa/
coverage:
  checked: '2026-11-26'
  detail: MCP documentation is served as HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://sylvarajob.com/mcp/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: SylvaraJob is a Spanish-focused job marketplace connecting small and medium-sized enterprises (PYMEs) with talent. The platform offers a simple three‑step process for companies to create an account, publish job offers, and find ideal candidates. It provides free access for job seekers, pay‑per‑post pricing for employers, and integrates with external job boards via connectors. SylvaraJob also offers an MCP connector for AI models to retrieve public job listings without authentication.
image: https://sylvarajob.com/assets/img/og_default.png?v=20260926a
layout: provider
modified: '2026-11-26'
name: SylvaraJob
nav: Providers
network: true
overview: 'SylvaraJob is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job Marketplace, Recruiting, Small Business, Spain, and Software-as-a-Service.


  SylvaraJob''s developer surface includes documentation and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 17.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SylvaraJob Domain Security
  slug: sylvarajob-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SylvaraJob Vulnerability Disclosure
  slug: sylvarajob-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sylvarajob-com
tags:
- Job Marketplace
- Recruiting
- Small Business
- Spain
- Software-as-a-Service
website: https://sylvarajob.com/
---
