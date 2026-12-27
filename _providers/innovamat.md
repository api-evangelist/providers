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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/innovamat/vendors/innovamat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innovamat-vendors.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.innovamat.com/
- group: agent
  href: https://artifacts.apis.io/innovamat/llms/innovamat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innovamat-llms.txt
- group: agent
  href: https://artifacts.apis.io/innovamat/well-known/innovamat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innovamat-well-known.yml
- group: other
  href: https://artifacts.apis.io/innovamat/hosts/innovamat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innovamat-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.innovamat.com/eu/s/?language=es
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innovamat.com/en/privacy-policy-app/
- group: company
  title: ''
  type: Blog
  url: https://www.innovamat.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.innovamat.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Innovamat
- group: auth
  href: https://artifacts.apis.io/innovamat/security/innovamat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/innovamat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/innovamat/security/innovamat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovamat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.innovamat.com
coverage:
  checked: '2026-12-04'
  detail: The main website returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://www.innovamat.com
  - status: 200
    url: https://help.innovamat.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Innovamat provides evidence‑based mathematics learning programs for early childhood, primary and secondary education. Their curriculum combines hands‑on manipulatives, game‑based activities, and diagnostic assessments to develop fluency and conceptual understanding. Innovamat also offers research resources, teacher training, and a library of white‑papers on math education efficacy.
layout: provider
modified: '2026-12-04'
name: Innovamat
nav: Providers
network: true
overview: 'Innovamat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Mathematics, Learning, Curriculum, and Research.


  Innovamat''s developer surface includes support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 18.4
      score: 16.1
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 51.8
    operational_transparency: 4.8
  previous_composite: 13.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innovamat/innovamat-2026-12-08T220644.png
security:
- kind: domain-security
  name: Innovamat Domain Security
  slug: innovamat-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Innovamat Trust Center
  slug: innovamat-trust-center
  summary_line: SOC 2
slug: innovamat
tags:
- Education
- Mathematics
- Learning
- Curriculum
- Research
website: https://www.innovamat.com
---
