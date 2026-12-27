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
- group: agent
  href: https://artifacts.apis.io/tec4u-solutions/llms/tec4u-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tec4u-solutions-llms.txt
- group: other
  href: https://artifacts.apis.io/tec4u-solutions/hosts/tec4u-solutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tec4u-solutions-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tec4u-solutions.com/fr/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tec4u-solutions.com/download/Datenschutz_D_tec4U-Solutions_GmbH.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://www.tec4u-solutions.com/en/news/
- group: auth
  href: https://artifacts.apis.io/tec4u-solutions/security/tec4u-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tec4u-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tec4u-solutions.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.tec4u-solutions.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: tec4U Solutions provides software and services for sustainable product development and process compliance. Their platform helps companies manage material compliance, CO2 balancing, digital product passports, and regulatory requirements such as EUDR, CSRD, REACH, and RoHS across industries including automotive, electronics, medical technology, and shipbuilding. The solution integrates with Teamcenter and offers modules for data cross, supply‑chain due‑diligence, and eco‑design, supporting multilingual access in German, English, and French.
image: https://www.tec4u-solutions.com/wp-content/uploads/2026/03/tec4U-Solutions.png
layout: provider
modified: '2026-12-20'
name: tec4U Solutions
nav: Providers
network: true
overview: tec4U Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sustainability, Material Compliance, Software, Environmental Regulations, and Multilingual.
random_paper: 18
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: tec4U Solutions Domain Security
  slug: tec4u-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tec4u-solutions
tags:
- Sustainability
- Material Compliance
- Software
- Environmental Regulations
- Multilingual
website: https://www.tec4u-solutions.com/
---
