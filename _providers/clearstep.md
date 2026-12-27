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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://content.clearstep.health/blog
- group: company
  title: ''
  type: Website
  url: https://clearstep.health/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.clearstep.health/
- group: auth
  href: https://artifacts.apis.io/clearstep/security/clearstep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearstep-domain-security.yml
created: '2026-07-17'
description: Clearstep is a digital health company whose clinical AI agents automate patient triage, scheduling, and care navigation for hospitals and health systems. Built on gold-standard, nurse-developed clinical protocols and integrated with Epic and other electronic health record systems, Clearstep's conversational Symptom Checker and Clinical Triage products help patients understand their symptoms and get routed to the right level of care, while reducing call-center and emergency-department burden for provider organizations. The company sells to leading health systems nationwide and is a Techstars-backed portfolio company.
image: https://www.clearstep.health/_assets/v11/9d5dbe8b655647df58d6ecc477375f00f3bf2212.png
layout: provider
modified: '2026-10-06'
name: Clearstep
nav: Providers
network: true
overview: 'Clearstep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Clinical Triage, and Symptom Checker.


  Clearstep''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.01
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clearstep/clearstep-2026-07-25T205549.png
security:
- kind: domain-security
  name: Clearstep Domain Security
  slug: clearstep-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Clearstep Trust Center
  slug: clearstep-trust-center
  summary_line: trust center published
slug: clearstep
tags:
- Company
- Healthcare
- Digital Health
- Clinical Triage
- Symptom Checker
- Patient Navigation
- Care Navigation
- AI Agents
- Scheduling
- Health Systems
website: https://clearstep.health/
---
