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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bernuvia-com/llms/bernuvia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bernuvia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bernuvia-com/hosts/bernuvia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bernuvia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bernuvia-com/vendors/bernuvia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bernuvia-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bernuvia-com/security/bernuvia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bernuvia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bernuvia.com/
created: '2026-11-02'
description: 'Bernuvia is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling. The company’s public site currently displays a maintenance page stating "We are improving Bernuvia". It notes that the Bernuvia team is adjusting the brand symbol and assures that purchases, balances and templates are safe while the site is under construction.'
layout: provider
modified: '2026-11-02'
name: Bernuvia
nav: Providers
network: true
overview: Bernuvia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Software-as-a-Service, Payments, and Templates.
random_paper: 24
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bernuvia Domain Security
  slug: bernuvia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bernuvia-com
tags:
- Company
- Finance
- Software-as-a-Service
- Payments
- Templates
website: https://bernuvia.com/
---
