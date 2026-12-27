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
- group: company
  title: ''
  type: Website
  url: https://www.marinuspharma.com
- group: other
  title: ''
  type: Company
  url: https://www.immedicaus.com/en
- group: auth
  href: https://artifacts.apis.io/marinus-pharmaceuticals/security/marinus-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marinus-pharmaceuticals-domain-security.yml
created: '2026-07-17'
description: Marinus Pharmaceuticals is a pharmaceutical company known for developing ganaxolone (brand name ZTALMY), a neuroactive steroid and GABA-A receptor modulator approved for the treatment of seizures associated with CDKL5 deficiency disorder (CDD). The company operated in the rare-disease and epilepsy space of the life-sciences industry. As of 2026 its corporate domain (marinuspharma.com) redirects to Immedica Pharma (immedicaus.com), reflecting the acquisition of Marinus and its ganaxolone franchise. Marinus was surfaced in the API Evangelist network as a portfolio company of Canaan Partners. As a clinical- and commercial-stage pharmaceutical company it does not publish a public developer API, SDKs, or machine-readable API surface; this profile therefore captures corporate identity and domain security signals only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marinus-pharmaceuticals.png
layout: provider
modified: '2026-07-20'
name: Marinus Pharmaceuticals
nav: Providers
network: true
overview: Marinus Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Life Sciences, Biotechnology, and Healthcare.
random_paper: 2
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Marinus Pharmaceuticals Domain Security
  slug: marinus-pharmaceuticals-domain-security
  summary_line: DMARC
slug: marinus-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Life Sciences
- Biotechnology
- Healthcare
- Rare Disease
- Epilepsy
- Neurology
website: https://www.marinuspharma.com
---
