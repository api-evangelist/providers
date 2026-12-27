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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ezbob/llms/ezbob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ezbob-llms.txt
- group: other
  href: https://artifacts.apis.io/ezbob/hosts/ezbob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ezbob-hosts.yml
- group: other
  href: https://artifacts.apis.io/ezbob/vendors/ezbob-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ezbob-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ezbob.com/about-us/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ezbob.com/about-us/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ezbob.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/ezbob/security/ezbob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ezbob-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ezbob.com
created: '2026-12-01'
description: ezbob Ltd. provides a modular, low‑code Core Lending Platform for financial institutions, enabling digital loan origination, underwriting, and servicing. Founded over a decade ago, ezbob serves banks and fintechs across Europe and the US, offering cloud‑based and on‑premise solutions that integrate with existing core banking systems. The platform supports a range of products including term loans, credit lines, credit cards, and revenue‑based financing, with compliance to GDPR, SOC2, and other regulations. ezbob’s technology aims to accelerate time‑to‑market, reduce operational costs, and enhance customer experiences through AI‑driven decisioning and open‑banking integrations.
image: https://ezbob.com/wp-content/uploads/2024/02/tagline-purple-8.jpg
layout: provider
modified: '2026-12-01'
name: ezbob
nav: Providers
network: true
overview: ezbob is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, and Banking.
random_paper: 10
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 10.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ezbob Domain Security
  slug: ezbob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ezbob
tags:
- Company
- Fintech
- Lending
- Banking
website: https://ezbob.com
---
