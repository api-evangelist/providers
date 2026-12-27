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
  href: https://artifacts.apis.io/optolanetechnologies/security/optolanetechnologies-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/optolanetechnologies-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/optolanetechnologies/hosts/optolanetechnologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optolanetechnologies-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.optolane.com/
- group: auth
  href: https://artifacts.apis.io/optolanetechnologies/security/optolanetechnologies-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/optolanetechnologies-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/optolanetechnologies/security/optolanetechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optolanetechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optolane.com
coverage:
  checked: '2026-12-17'
  detail: Unable to reach any provider domain to locate documentation or OpenAPI spec.
  evidence:
  - status: unreachable
    url: https://optolanetechnologies.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Optolanetechnologies, operating under the brand OPTOLANE, provides a range of molecular diagnostic kits and life‑science research tools, including PCR‑based assays for hematology, oncology, infectious diseases, and veterinary applications. Their product portfolio features kits such as Dr. PCR™ BCR‑ABL1 detection, Kaira™ viral detection kits, and Genoplexor™ panels for malaria and eczema, serving laboratories worldwide.
layout: provider
modified: '2026-12-17'
name: Optolanetechnologies
nav: Providers
network: true
overview: 'Optolanetechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Diagnostics, Molecular Assays, and Biotechnology.


  Optolanetechnologies'' developer surface includes documentation and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 12.1
      score: 9.9
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 7.2
  provenance:
    mcp: unknown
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
  name: Optolanetechnologies Domain Security
  slug: optolanetechnologies-domain-security
  summary_line: TLSv1.2
- kind: vulnerability-disclosure
  name: Optolanetechnologies Vulnerability Disclosure
  slug: optolanetechnologies-vulnerability-disclosure
  summary_line: no policy recorded
slug: optolanetechnologies
tags:
- Company
- Life Sciences
- Diagnostics
- Molecular Assays
- Biotechnology
website: https://optolane.com
---
