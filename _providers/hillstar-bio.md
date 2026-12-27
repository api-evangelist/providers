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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hillstar-bio/well-known/hillstar-bio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hillstar-bio-well-known.yml
- group: other
  href: https://artifacts.apis.io/hillstar-bio/hosts/hillstar-bio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hillstar-bio-hosts.yml
- group: auth
  href: https://artifacts.apis.io/hillstar-bio/security/hillstar-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hillstar-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hillstarbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hillstarbio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hillstarbio.com/terms-of-use/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered on the API host.
  evidence:
  - status: 0
    url: https://api.hillstarbio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Hillstar Bio is a biotechnology company focused on developing precision immunotherapies for autoimmune diseases. By targeting and depleting pathogenic immune cells while sparing healthy ones, they aim to achieve durable immune reset for patients. The company is based in Boston, MA, and is advancing a pipeline of novel therapeutics backed by scientific rigor and patient‑centered innovation.
image: https://hillstarbio.com/wp-content/uploads/2025/07/careers-team-members-img-f6d806b60a4da54375a094686256e639.webp
layout: provider
modified: '2026-12-03'
name: Hillstar Bio
nav: Providers
network: true
overview: Hillstar Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Autoimmune, Therapeutics, and Clinical Trials.
random_paper: 26
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hillstar-bio/hillstar-bio-2026-12-08T214658.png
security:
- kind: domain-security
  name: Hillstar Bio Domain Security
  slug: hillstar-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hillstar-bio
tags:
- Company
- Biotechnology
- Autoimmune
- Therapeutics
- Clinical Trials
website: https://hillstarbio.com/
---
