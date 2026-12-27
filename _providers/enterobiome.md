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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/enterobiome/security/enterobiome-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/enterobiome-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/enterobiome/hosts/enterobiome-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enterobiome-hosts.yml
- group: auth
  href: https://artifacts.apis.io/enterobiome/security/enterobiome-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enterobiome-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enterobiome/security/enterobiome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enterobiome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enterobiome.com
coverage:
  checked: '2026-12-01'
  detail: The provider's website serves only HTML pages with no machine‑readable OpenAPI, GraphQL, or other contract files.
  evidence:
  - status: 200
    url: https://enterobiome.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Enterobiome (주)엔테로바이옴 is a human microbiome R&D company based in Goyang, South Korea. It focuses on developing microbiome‑based solutions to improve human health, offering research, patents, and consulting services. The company emphasizes scientific innovation, collaboration with academic institutions, and aims to translate microbiome science into practical health applications for consumers and partners.
layout: provider
modified: '2026-12-01'
name: Enterobiome
nav: Providers
network: true
overview: Enterobiome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Microbiome, R&D, Health, and South Korea.
random_paper: 17
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 5.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 5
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
    discoverability: 44.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enterobiome Domain Security
  slug: enterobiome-domain-security
  summary_line: TLSv1.2
- kind: vulnerability-disclosure
  name: Enterobiome Vulnerability Disclosure
  slug: enterobiome-vulnerability-disclosure
  summary_line: no policy recorded
slug: enterobiome
tags:
- Company
- Microbiome
- R&D
- Health
- South Korea
website: https://enterobiome.com
---
