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
- group: other
  href: https://artifacts.apis.io/karisbio/hosts/karisbio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karisbio-hosts.yml
- group: auth
  href: https://artifacts.apis.io/karisbio/security/karisbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karisbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kadisbio.com
- group: docs
  title: ''
  type: Documentation
  url: https://kadisbio.com/science-2/technology
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kadisbio.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kadisbio.com/privacy-policy/
coverage:
  checked: '2026-12-05'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 0
    url: https://api.kadisbio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Karisbio is a biotechnology company focused on developing innovative cell‑based therapies for cardiovascular diseases. Leveraging patented induced pluripotent stem cell (iPSC) technology, the firm creates endothelial cells to promote neovascularization, targeting conditions such as peripheral artery disease, myocardial ischemia, and diabetic complications. With over two decades of experience, Karisbio operates research, manufacturing, and clinical development facilities in Seoul, Korea, and collaborates internationally to advance regenerative medicine.
layout: provider
modified: '2026-12-04'
name: Karisbio
nav: Providers
network: true
overview: 'Karisbio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Therapy, Regenerative Medicine, Cardiovascular, and Company.


  Karisbio''s developer surface includes documentation and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.73
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karisbio/karisbio-2026-12-08T222444.png
security:
- kind: domain-security
  name: Karisbio Domain Security
  slug: karisbio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: karisbio
tags:
- Biotechnology
- Cell Therapy
- Regenerative Medicine
- Cardiovascular
- Company
website: https://kadisbio.com
---
