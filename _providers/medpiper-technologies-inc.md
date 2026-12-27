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
  href: https://artifacts.apis.io/medpiper-technologies-inc/llms/medpiper-technologies-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medpiper-technologies-inc-llms.txt
- group: other
  href: https://artifacts.apis.io/medpiper-technologies-inc/hosts/medpiper-technologies-inc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/medpiper-technologies-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/medpiper-technologies-inc/vendors/medpiper-technologies-inc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/medpiper-technologies-inc-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MedPiper
- group: auth
  href: https://artifacts.apis.io/medpiper-technologies-inc/security/medpiper-technologies-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medpiper-technologies-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medpiper.com
coverage:
  checked: '2026-12-22'
  detail: Unable to retrieve an OpenAPI spec from the API host https://api.medpiper.com/openapi.json
  evidence:
  - status: error
    url: https://api.medpiper.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: MedPiper Technologies, Inc is an AI-native commercial insurance startup founded in Y Combinator S20. It focuses on trade credit insurance and receivables risk in India, leveraging AI underwriting to assess buyer exposure, invoice reconciliation, and risk evidence. The company aims to become a licensed commercial insurer, expanding into cargo, property, robotics, AI infrastructure, and clean energy risk lines. MedPiper partners with insurance carriers and offers a platform for AI-driven underwriting and risk management.
layout: provider
modified: '2026-12-21'
name: MedPiper Technologies, Inc
nav: Providers
network: true
overview: MedPiper Technologies, Inc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Artificial Intelligence, Trade Credit, and Risk Management.
random_paper: 22
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 16.6
      score: 2.8
      weight: 0.15
    base: 5.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MedPiper Technologies, Inc Domain Security
  slug: medpiper-technologies-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: medpiper-technologies-inc
tags:
- Company
- Insurance
- Artificial Intelligence
- Trade Credit
- Risk Management
website: https://www.medpiper.com
---
