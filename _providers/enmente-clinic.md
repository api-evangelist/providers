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
    agent_skills: partial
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/enmente-clinic/security/enmente-clinic-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/enmente-clinic-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/enmente-clinic/llms/enmente-clinic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enmente-clinic-llms.txt
- group: auth
  href: https://artifacts.apis.io/enmente-clinic/well-known/enmente-clinic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enmente-clinic-security.txt
- group: agent
  href: https://artifacts.apis.io/enmente-clinic/well-known/enmente-clinic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enmente-clinic-well-known.yml
- group: other
  href: https://artifacts.apis.io/enmente-clinic/hosts/enmente-clinic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enmente-clinic-hosts.yml
- group: other
  href: https://artifacts.apis.io/enmente-clinic/vendors/enmente-clinic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enmente-clinic-vendors.yml
- group: auth
  href: https://artifacts.apis.io/enmente-clinic/security/enmente-clinic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enmente-clinic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enmente-clinic/security/enmente-clinic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enmente-clinic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enmente.clinic/
- group: company
  title: ''
  type: Blog
  url: https://enmente.clinic/blog/
- group: operate
  title: ''
  type: Contact
  url: https://enmente.clinic/contacto/
- group: start
  title: ''
  type: GettingStarted
  url: https://enmente.clinic/agendar/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://enmente.clinic/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: No public API documentation or machine‑readable contract was found; the /api endpoint returns 404.
  evidence:
  - status: 404
    url: https://enmente.clinic/api
  reason: tenant-only
  state: none
created: '2026-11-06'
description: EnMente® Salud Mental Online is a Chilean tele‑health clinic offering psychiatric and psychological consultations via video call. With over 60,000 consultations, it provides services to public health beneficiaries, offers a 10% discount for Fonasa members, and integrates with health insurance. The platform emphasizes accessible mental health care, secure video sessions, and a team of licensed professionals.
image: https://enmente.clinic/og-enmente.png
layout: provider
modified: '2026-11-06'
name: EnMente® Salud Mental Online
nav: Providers
network: true
overview: 'EnMente® Salud Mental Online is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Telehealth, Mental Health, Chile, and Psychiatry.


  EnMente® Salud Mental Online''s developer surface includes engineering blog, getting-started guide, and 11 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.81
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.2
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EnMente® Salud Mental Online Domain Security
  slug: enmente-clinic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EnMente® Salud Mental Online Vulnerability Disclosure
  slug: enmente-clinic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: enmente-clinic
tags:
- Health
- Telehealth
- Mental Health
- Chile
- Psychiatry
website: https://enmente.clinic/
---
