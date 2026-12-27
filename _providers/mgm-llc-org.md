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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mgm-llc-org/mcp/mgm-llc-org-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/mgm-llc-org-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/mgm-llc-org/hosts/mgm-llc-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mgm-llc-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/mgm-llc-org/vendors/mgm-llc-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mgm-llc-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mgm-llc-org/security/mgm-llc-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mgm-llc-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mgm-llc.org/
coverage:
  checked: '2026-10-30'
  detail: No machine‑readable API specification was found on the provider’s site.
  evidence:
  - status: 200
    url: https://mgm-llc.org/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: MGM合同会社 (MGM LLC) is a Tokyo‑based software development company offering free web tools, mobile apps, and developer‑focused SaaS services. Their portfolio includes calculators, personality quizzes, astrology, IQ tests, and AI‑agent tools such as AgentPing, AgentCron, and Formcatch. All services are provided with free plans and aim to help users quickly obtain calculations, diagnostics, or integrate notifications into AI workflows. The company emphasizes privacy, provides a detailed privacy policy, and operates under Japanese corporate regulations.
layout: provider
modified: '2026-10-30'
name: mgm-llc-org
nav: Providers
network: true
overview: mgm-llc-org is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Software-as-a-Service, Tools, and Japan.
random_paper: 14
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.73
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mgm-llc-org/mgm-llc-org-2026-11-03T135547.png
security:
- kind: domain-security
  name: mgm-llc-org Domain Security
  slug: mgm-llc-org-domain-security
  summary_line: TLSv1.3
slug: mgm-llc-org
tags:
- Company
- Software
- Software-as-a-Service
- Tools
- Japan
website: https://mgm-llc.org/
---
