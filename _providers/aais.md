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
  href: https://artifacts.apis.io/aais/llms/aais-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aais-llms.txt
- group: other
  href: https://artifacts.apis.io/aais/hosts/aais-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aais-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aaisonline.com/category/news/press-release/
- group: auth
  href: https://artifacts.apis.io/aais/security/aais-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aais-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aaisonline.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aaisonline.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aaisonline.com/index.php/terms-of-use/
- group: operate
  title: ''
  type: Contact
  url: https://aaisonline.com/contact/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://aaisonline.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: The American Association of Insurance Services (AAIS) is a not‑for‑profit advisory organization founded in 1936 that provides insurance forms, manuals, rating guidance, and data‑technology solutions to member insurance carriers across the United States. It offers a broad portfolio of products and services—including personal and commercial lines, regulatory compliance, onboarding, actuarial services, statistical data management, and the openIDL platform—aimed at delivering value, compliance support, and innovative analytics to its members.
layout: provider
modified: '2026-11-15'
name: American Association of Insurance Services
nav: Providers
network: true
overview: American Association of Insurance Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Not-for-profit, Data Technology, Advisory Services, and Membership.
random_paper: 14
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: American Association of Insurance Services Domain Security
  slug: aais-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aais
tags:
- Insurance
- Not-for-profit
- Data Technology
- Advisory Services
- Membership
website: https://aaisonline.com/
---
