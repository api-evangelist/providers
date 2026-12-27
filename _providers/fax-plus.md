---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: verified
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/fax-plus/plans/fax-plus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fax-plus-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fax-plus/llms/fax-plus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fax-plus-llms.txt
- group: other
  href: https://artifacts.apis.io/fax-plus/a2a/fax-plus-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fax-plus-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fax-plus/well-known/fax-plus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fax-plus-well-known.yml
- group: other
  href: https://artifacts.apis.io/fax-plus/hosts/fax-plus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fax-plus-hosts.yml
- group: other
  href: https://artifacts.apis.io/fax-plus/vendors/fax-plus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fax-plus-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.fax.plus/help/how-to-schedule-a-fax
- group: auth
  title: ''
  type: Security
  url: https://www.fax.plus/resources/compliance/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fax.plus/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://apidoc.fax.plus/
- group: auth
  href: https://artifacts.apis.io/fax-plus/security/fax-plus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fax-plus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fax.plus/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apidoc.fax.plus/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://apidoc.fax.plus/.well-known/skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://apidoc.fax.plus/mcp
  - status: 200
    url: https://fax.plus/
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: Fax.Plus provides a secure, HIPAA‑compliant online fax service that lets users send and receive faxes via computer, mobile devices, or email. The platform supports enterprises, small‑medium businesses, and individuals, offering features such as digital signatures, cloud storage integration, and robust security controls. Users can manage fax numbers, view transmission logs, and automate workflows through the service’s web interface and mobile apps.
image: https://cdn.prod.website-files.com/654a9caac388eec297a5ab1c/654aa0706ff433dfaeab03e8_Opengraph.jpg
layout: provider
modified: '2026-11-07'
name: Fax.Plus
nav: Providers
network: true
overview: 'Fax.Plus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fax, Communications, Cloud, HIPAA, and Software-as-a-Service.


  Fax.Plus'' developer surface includes support, pricing, documentation, and 11 more developer resources.'
plans:
- name: Fax.Plus Plans Pricing
  plan_count: 5
  slug: fax-plus-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fax.Plus Domain Security
  slug: fax-plus-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fax-plus
tags:
- Fax
- Communications
- Cloud
- HIPAA
- Software-as-a-Service
website: https://fax.plus/
---
