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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/finto/llms/finto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finto-llms.txt
- group: other
  href: https://artifacts.apis.io/finto/hosts/finto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finto-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gofinto.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gofinto.com/de/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://www.gofinto.com/blog
- group: auth
  href: https://artifacts.apis.io/finto/security/finto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gofinto.com/
coverage:
  checked: '2026-12-16'
  detail: The provider's website does not expose any public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://www.gofinto.com/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Finto provides an AI‑driven invoice‑to‑pay automation platform that streamlines the entire financial workflow—from capturing invoices and extracting data, through approval routing, to posting journal entries in ERP systems. The solution integrates with major enterprise tools such as SAP, DATEV, and Microsoft Business Central, eliminating manual data entry and reducing processing time. By leveraging large‑language‑model agents, Finto can interpret unstructured documents, reconcile discrepancies, and ensure compliance with accounting standards, all without requiring user clicks. Founded in 2023 and backed by Y‑Combinator, the company aims to modernize finance operations for midsize and large organizations.
image: https://framerusercontent.com/assets/YqKrFTdJNDP5eGTEO1RrwNyRIw.jpg
layout: provider
modified: '2026-12-16'
name: Finto
nav: Providers
network: true
overview: 'Finto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Automation, Artificial Intelligence, Invoice Processing, and Software-as-a-Service.


  Finto''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finto Domain Security
  slug: finto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finto
tags:
- Finance
- Automation
- Artificial Intelligence
- Invoice Processing
- Software-as-a-Service
- Company
website: https://www.gofinto.com/
---
