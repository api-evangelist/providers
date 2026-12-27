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
  href: https://artifacts.apis.io/readout-ai/hosts/readout-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/readout-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/readout-ai/security/readout-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/readout-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://readout.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://readout.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://readout.ai/blog/
- group: operate
  title: ''
  type: FAQ
  url: https://readout.ai/home/faq/
- group: operate
  title: ''
  type: Contact
  url: https://readout.ai/contact-us/
created: '2026-12-20'
description: Readout AI provides AI-powered automation for clinical trial data analysis, cleaning, reporting and visualization. The platform streamlines trial workflows, reduces manual effort by up to 85%, and ensures data privacy by deleting uploaded data after processing. It supports generating statistical tables, graphs, and regulatory compliant reports, helping life‑science organizations accelerate study timelines and improve data quality.
layout: provider
modified: '2026-12-20'
name: Readout AI
nav: Providers
network: true
overview: 'Readout AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Clinical Trials, Data Automation, and Life Sciences.


  Readout AI''s developer surface includes engineering blog, FAQ, and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Readout AI Domain Security
  slug: readout-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: readout-ai
tags:
- Company
- Artificial Intelligence
- Clinical Trials
- Data Automation
- Life Sciences
website: https://readout.ai
---
