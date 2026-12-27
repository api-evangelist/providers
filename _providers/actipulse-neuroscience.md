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
- group: auth
  href: https://artifacts.apis.io/actipulse-neuroscience/well-known/actipulse-neuroscience-actipulse-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/actipulse-neuroscience-actipulse-security.txt
- group: agent
  href: https://artifacts.apis.io/actipulse-neuroscience/well-known/actipulse-neuroscience-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/actipulse-neuroscience-well-known.yml
- group: other
  href: https://artifacts.apis.io/actipulse-neuroscience/hosts/actipulse-neuroscience-hosts.yml
  title: ''
  type: Hosts
  url: hosts/actipulse-neuroscience-hosts.yml
- group: auth
  href: https://artifacts.apis.io/actipulse-neuroscience/security/actipulse-neuroscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actipulse-neuroscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.actipulseneuroscience.com
- group: company
  title: ''
  type: Blog
  url: https://actipulse.com/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://actipulse.com/politica-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://actipulse.com/terminos-condiciones
coverage:
  checked: '2026-12-07'
  detail: The company provides neuro‑tech devices and does not expose a public developer API.
  evidence:
  - status: 200
    url: https://actipulse.com
  reason: not-a-software-company
  state: none
created: '2026-12-06'
description: Actipulse Neuroscience is a neuro‑tech company specializing in the research and engineering of non‑invasive brain stimulation technologies. Backed by Y Combinator with offices in Paris and Cambridge, MA, they develop transcranial neuromodulation devices targeting psychiatric and neurological disorders, aiming to innovate treatments for neurodegenerative diseases.
layout: provider
modified: '2026-12-06'
name: Actipulse Neuroscience
nav: Providers
network: true
overview: 'Actipulse Neuroscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neurotechnology, Brain Stimulation, Medical Devices, and Healthcare.


  Actipulse Neuroscience''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 12.1
      score: 10.4
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/actipulse-neuroscience/actipulse-neuroscience-2026-12-08T090928.png
security:
- kind: domain-security
  name: Actipulse Neuroscience Domain Security
  slug: actipulse-neuroscience-domain-security
  summary_line: TLSv1.3
slug: actipulse-neuroscience
tags:
- Company
- Neurotechnology
- Brain Stimulation
- Medical Devices
- Healthcare
website: http://www.actipulseneuroscience.com
---
