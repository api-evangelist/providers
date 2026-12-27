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
  href: https://artifacts.apis.io/entelexo-biotherapeutics/hosts/entelexo-biotherapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entelexo-biotherapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/entelexo-biotherapeutics/security/entelexo-biotherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entelexo-biotherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.entelexo.com/
created: '2026-12-15'
description: Entelexo Biotherapeutics (Entelexo, Inc) is a Y Combinator-backed biotechnology company developing novel methods of engineering therapeutic exosomes. Its proprietary engineering platform builds exosomes designed to deliver messages to multiple, specific cell types simultaneously, which it applies to autoimmune diseases such as rheumatoid arthritis, Crohn's disease and psoriasis, with a pipeline of drug candidates de-risked using human cell assays. The company publishes a marketing website only; no public API, developer portal or documentation was found.
image: https://www.entelexo.com/wp-content/uploads/2022/06/cropped-entelexo_favicon-01-270x270.png
layout: provider
modified: '2026-12-15'
name: Entelexo Biotherapeutics
nav: Providers
network: true
overview: Entelexo Biotherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Exosomes, and Autoimmune Diseases.
random_paper: 4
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
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance:
    mcp: derived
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
  name: Entelexo Biotherapeutics Domain Security
  slug: entelexo-biotherapeutics-domain-security
  summary_line: TLSv1.3
slug: entelexo-biotherapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Exosomes
- Autoimmune Diseases
- Drug Development
- Life Sciences
website: https://www.entelexo.com/
---
