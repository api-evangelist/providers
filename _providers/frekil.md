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
- group: agent
  href: https://artifacts.apis.io/frekil/llms/frekil-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frekil-llms.txt
- group: other
  href: https://artifacts.apis.io/frekil/hosts/frekil-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frekil-hosts.yml
- group: other
  href: https://artifacts.apis.io/frekil/vendors/frekil-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frekil-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.frekil.com/product/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frekil.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frekil.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.frekil.com/blog/
- group: auth
  href: https://artifacts.apis.io/frekil/security/frekil-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frekil-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frekil.com
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract discovered at api.frekil.com.
  evidence:
  - status: no-response
    url: https://api.frekil.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Frekil offers an AI‑driven platform that generates end‑to‑end real‑world evidence (RWE) studies. It connects to a client’s clinical data in the cloud and automates protocol design, cohort creation, statistical analysis, and final reporting for pharmaceutical companies, biotech teams, CROs, and clinical researchers. The platform follows regulatory standards such as ICH M14 and 21 CFR Part 11, providing transparent, auditable code and results.
image: https://www.frekil.com/og-image.png
layout: provider
modified: '2026-12-16'
name: Frekil
nav: Providers
network: true
overview: 'Frekil is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real-World Evidence, Clinical Research, and Data Analytics.


  Frekil''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 12.1
      score: 11.9
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Frekil Domain Security
  slug: frekil-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frekil
tags:
- Real-World Evidence
- Clinical Research
- Data Analytics
website: https://www.frekil.com
---
