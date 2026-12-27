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
- description: API providing access to Medical AI Alliance data and tools.
  name: Medical AI Alliance API
  slug: medical-ai-alliance-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/medicalaialliance-org/llms/medicalaialliance-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medicalaialliance-org-llms.txt
- group: other
  href: https://artifacts.apis.io/medicalaialliance-org/hosts/medicalaialliance-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medicalaialliance-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/medicalaialliance-org/vendors/medicalaialliance-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medicalaialliance-org-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://medicalaialliance.org/en/news
- group: auth
  href: https://artifacts.apis.io/medicalaialliance-org/security/medicalaialliance-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medicalaialliance-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medicalaialliance.org/
- group: docs
  title: ''
  type: Documentation
  url: https://medicalaialliance.org/en/
- group: agent
  title: ''
  type: MCP
  url: https://medicalaialliance.org/en/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medicalaialliance.org/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medicalaialliance.org/en/terms
- group: operate
  title: ''
  type: Contact
  url: https://medicalaialliance.org/en/contact
coverage:
  checked: '2026-11-18'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC contracts were found.
  evidence:
  - status: 200
    url: https://medicalaialliance.org/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Medical AI Alliance (MAA) is a Korean-based consortium that connects biopharma, medical AI, device manufacturers, and clinical networks. It publishes an index of over 423 Korean listed medical companies and more than 42,000 regulatory records in both Korean and English, providing structured, governance‑backed collaboration to advance healthcare innovation across the ecosystem.
image: https://medicalaialliance.org/og-image.png
layout: provider
modified: '2026-11-18'
name: Medical AI Alliance
nav: Providers
network: true
overview: 'Medical AI Alliance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical AI, Biotechnology, Healthcare, and Consortium.


  Medical AI Alliance''s developer surface includes documentation and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medicalaialliance-org/medicalaialliance-org-2026-12-08T230547.png
security:
- kind: domain-security
  name: Medical AI Alliance Domain Security
  slug: medicalaialliance-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medicalaialliance-org
tags:
- Company
- Medical AI
- Biotechnology
- Healthcare
- Consortium
website: https://medicalaialliance.org/
---
