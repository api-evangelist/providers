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
  href: https://artifacts.apis.io/mitoimmunetherapeutics/security/mitoimmunetherapeutics-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mitoimmunetherapeutics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mitoimmunetherapeutics/security/mitoimmunetherapeutics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mitoimmunetherapeutics-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/mitoimmunetherapeutics/hosts/mitoimmunetherapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mitoimmunetherapeutics-hosts.yml
- group: auth
  href: https://artifacts.apis.io/mitoimmunetherapeutics/security/mitoimmunetherapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitoimmunetherapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mitoimmune.com
coverage:
  checked: '2026-12-19'
  detail: The company's front page serves only a JavaScript shell, preventing access to machine‑readable documentation.
  evidence:
  - status: 200
    url: https://www.mitoimmune.com
  reason: js-shell
  state: unreadable
created: '2026-12-16'
description: MitoImmune Therapeutics Inc. develops innovative mitochondrial‑targeted therapeutics for diseases such as oral mucositis, graft‑versus‑host disease, Alzheimer’s disease, and Friedreich’s ataxia. The company focuses on cell‑death pathways, ferroptosis, and high‑BBB‑penetration platforms (MIT‑Platform, BIM & PIM technologies) to create novel drug candidates. It operates from Seoul, Korea, and provides detailed information on its vision, history, leadership, and product pipeline via its website.
layout: provider
modified: '2026-12-16'
name: Mitoimmunetherapeutics
nav: Providers
network: true
overview: Mitoimmunetherapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Mitochondria, and South Korea.
random_paper: 29
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 5.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.7
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mitoimmunetherapeutics Domain Security
  slug: mitoimmunetherapeutics-domain-security
  summary_line: TLSv1.2
- kind: vulnerability-disclosure
  name: Mitoimmunetherapeutics Vulnerability Disclosure
  slug: mitoimmunetherapeutics-vulnerability-disclosure
  summary_line: no policy recorded
slug: mitoimmunetherapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Mitochondria
- South Korea
website: https://www.mitoimmune.com
---
