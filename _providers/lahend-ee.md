---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/lahend-ee/security/lahend-ee-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lahend-ee-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/lahend-ee/llms/lahend-ee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lahend-ee-llms.txt
- group: auth
  href: https://artifacts.apis.io/lahend-ee/well-known/lahend-ee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lahend-ee-security.txt
- group: agent
  href: https://artifacts.apis.io/lahend-ee/well-known/lahend-ee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lahend-ee-well-known.yml
- group: other
  href: https://artifacts.apis.io/lahend-ee/hosts/lahend-ee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lahend-ee-hosts.yml
- group: other
  href: https://artifacts.apis.io/lahend-ee/vendors/lahend-ee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lahend-ee-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lahend-ee/security/lahend-ee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lahend-ee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lahend-ee/security/lahend-ee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lahend-ee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lahend.ee/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lahend.ee/.well-known/agent-skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://lahend.ee/api/mcp
  - status: 200
    url: https://lahend.ee/
  reason: no-developer-program
  state: none
created: '2026-11-14'
description: Lahend.ee provides a free, searchable database of Estonian court decisions, statutes, and EU law texts. Users can query legal documents in Estonian without registration, accessing millions of case law entries, statutes, and European directives. The platform offers machine-readable MCP interface for integration, supporting legal research, analytics, and AI applications across the Estonian legal system.
image: https://lahend.ee/api/lahend-og?title=Eesti+kohtulahendite+otsing&sub=Tasuta+t%C3%A4istekstiotsing%2C+seotud+ettev%C3%B5tetega&eyebrow=Kohtulahendid
layout: provider
modified: '2026-11-14'
name: lahend.ee
nav: Providers
network: true
overview: lahend.ee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Estonia, Open Data, and Court Decisions.
random_paper: 27
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 13.3
      score: 14.4
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lahend-ee/lahend-ee-2026-12-08T223836.png
security:
- kind: domain-security
  name: lahend.ee Domain Security
  slug: lahend-ee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: lahend.ee Vulnerability Disclosure
  slug: lahend-ee-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lahend-ee
tags:
- Legal Tech
- Estonia
- Open Data
- Court Decisions
website: https://lahend.ee/
---
