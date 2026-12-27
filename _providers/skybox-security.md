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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/skybox-security/security/skybox-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skybox-security-domain-security.yml
coverage:
  checked: '2026-08-28'
  detail: Skybox Security ceased operations on 2026-02-24 and Tufin bought a limited part of its assets; www.skyboxsecurity.com and docs.skyboxsecurity.com now 301 to tufin.com/tufin-expresspath-program and tufin.com/developers, api. and developer.skyboxsecurity.com no longer resolve, and every /.well-known/* path returns the same catch-all Tufin HTML page rather than a Skybox document.
  evidence:
  - status: 301
    url: https://www.skyboxsecurity.com/
  - status: 301
    url: https://docs.skyboxsecurity.com/OnlineDocs/Content
  - status: 200
    url: https://www.skyboxsecurity.com/.well-known/agent-card.json
  - status: 0
    url: https://api.skyboxsecurity.com/
  reason: defunct
  state: none
created: '2026-08-28'
description: Skybox Security was a cybersecurity vendor, headquartered in San Jose, California with R&D in Israel, whose Security Posture Management Platform combined attack surface visibility, network modelling and attack-path analysis, firewall assurance and change management, vulnerability and exposure management, and its own threat intelligence feed for large hybrid enterprise and OT networks. It raised roughly $335 million in venture and private-equity funding, including a $50 million round in February 2023, before ceasing operations on February 24, 2025 and laying off approximately 300 employees across the United States and Israel. Tufin acquired a limited portion of Skybox's business and technology and retained select personnel, but did not assume Skybox's customer contracts or support obligations; it instead runs an "ExpressPath for Skybox Customers" migration programme onto the Tufin Orchestration Suite. Skybox exposed a REST API and integrations (Splunk, ServiceNow, Elasticsearch)
  to its customers, but the reference lived behind customer/partner credentials at docs.skyboxsecurity.com and no machine-readable contract was ever published publicly. Every skyboxsecurity.com host now 301-redirects into tufin.com, so nothing served on those hosts can be attributed to Skybox any longer.
layout: provider
modified: '2026-09-15'
name: Skybox Security
nav: Providers
network: true
overview: Skybox Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Network Security, and Vulnerability Management.
random_paper: 5
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skybox Security Domain Security
  slug: skybox-security-domain-security
  summary_line: TLSv1.3 · DMARC
slug: skybox-security
tags:
- Company
- Security
- Cybersecurity
- Network Security
- Vulnerability Management
- Firewall Management
- Security Posture Management
- Threat Intelligence
- Attack Surface Management
- Defunct
---
