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
  href: https://artifacts.apis.io/siriustherapeutics/hosts/siriustherapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/siriustherapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/siriustherapeutics/security/siriustherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siriustherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.siriusrna.com/
- group: company
  title: ''
  type: Blog
  url: https://www.siriusrna.com/companynews/
- group: operate
  title: ''
  type: Support
  url: https://www.siriusrna.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.siriusrna.com/privacy/
created: '2026-12-21'
description: Sirius Therapeutics, Inc. (靖因药业) is an international clinical-stage biotech company developing novel siRNA / RNAi therapies for chronic diseases, with a focus on cardiovascular risk such as Lp(a) reduction (SRSD216) and obesity (SRSD384, an INHBE-targeting siRNA). It is backed by investors including OrbiMed, Creacion Ventures, Hankang Capital and Delos Capital. The company publishes a corporate website with news, pipeline and contact information; no public developer API, documentation or developer portal was found.
image: https://www.siriusrna.com/theme/default/images/logo.png
layout: provider
modified: '2026-12-24'
name: Sirius Therapeutics
nav: Providers
network: true
overview: 'Sirius Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, RNAi, siRNA, and Therapeutics.


  Sirius Therapeutics'' developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sirius Therapeutics Domain Security
  slug: siriustherapeutics-domain-security
  summary_line: DMARC
slug: siriustherapeutics
tags:
- Company
- Biotechnology
- RNAi
- siRNA
- Therapeutics
- Cardiovascular
- Pharmaceuticals
- Clinical Stage
website: https://www.siriusrna.com/
---
