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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/covera/security/covera-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/covera-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/covera/security/covera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.covera-agents.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.covera-agents.com/
- group: company
  title: ''
  type: Blog
  url: https://www.covera-agents.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.covera-agents.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.covera-agents.com/legal
created: '2026-12-14'
description: Covera provides AI-powered tools for insurance agents and brokers, automating data collection, quote comparison, renewal timelines, and workflow management across carrier portals. The platform offers free calculators, integration with major insurers, and a secure workspace to streamline sales and compliance, while ensuring data is hosted in the US and never used to train models. Backed by Y Combinator, Covera aims to reduce administrative overhead and boost productivity for independent agencies.
layout: provider
modified: '2026-12-14'
name: Covera
nav: Providers
network: true
overview: 'Covera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Insurance, Agents, Automation, and Software-as-a-Service.


  Covera''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 16.6
      score: 19.1
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.51
  coverage:
    artifact_dirs: 2
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Covera Domain Security
  slug: covera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Covera Vulnerability Disclosure
  slug: covera-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: covera
tags:
- Artificial Intelligence
- Insurance
- Agents
- Automation
- Software-as-a-Service
website: https://www.covera-agents.com
---
