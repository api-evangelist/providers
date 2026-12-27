---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/openpath-sh/plans/openpath-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openpath-sh-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/openpath-sh/hosts/openpath-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openpath-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/openpath-sh/vendors/openpath-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openpath-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openpathcollective.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openpathcollective.org/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://openpathcollective.org/pricing-and-eligibility-for-affordable-therapy/
- group: company
  title: ''
  type: Newsroom
  url: https://openpathcollective.org/news/
- group: start
  title: ''
  type: Login
  url: https://openpathcollective.org/login
- group: auth
  href: https://artifacts.apis.io/openpath-sh/security/openpath-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openpath-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openpathcollective.org/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.openpathcollective.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Open Path Psychotherapy Collective is a nonprofit organization dedicated to providing affordable and accessible mental health care. It offers low‑cost psychotherapy to individuals in financial need across the United States and Canada, connecting them with qualified therapists through a sliding‑scale model. The mission is to reduce economic barriers to mental health services and promote wellbeing for underserved communities.
image: https://openpathcollective.org/wp-content/uploads/2026/01/oppc-share-image.jpg
layout: provider
modified: '2026-11-19'
name: Open Path Psychotherapy Collective
nav: Providers
network: true
overview: 'Open Path Psychotherapy Collective is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Mental Health, Therapy, Affordable Care, and United States.


  Open Path Psychotherapy Collective''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: Open Path Psychotherapy Collective Plans Pricing
  plan_count: 1
  slug: openpath-sh-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Open Path Psychotherapy Collective Domain Security
  slug: openpath-sh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openpath-sh
tags:
- Non-Profit
- Mental Health
- Therapy
- Affordable Care
- United States
- Canada
website: https://openpathcollective.org/
---
