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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://oradian.com
- group: company
  title: ''
  type: Blog
  url: https://oradian.com/insights
- group: operate
  title: ''
  type: Support
  url: https://oradian.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oradian.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oradian
- group: agent
  href: https://artifacts.apis.io/oradian/llms/oradian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oradian-llms.txt
- group: auth
  href: https://artifacts.apis.io/oradian/security/oradian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oradian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/oradian/security/oradian-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oradian-trust-center.yml
- group: design
  href: https://artifacts.apis.io/oradian/conformance/oradian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oradian-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://oradian.com/security
- group: other
  href: https://artifacts.apis.io/oradian/privacy/oradian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oradian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oradian/compliance/oradian-compliance.yml
  title: ''
  type: Attestations
  url: compliance/oradian-compliance.yml
created: '2026-07-17'
description: Oradian is an AI-native, cloud-based core banking platform that helps banks, lenders, microfinance institutions, and fintechs in Asia, Africa, and Europe replace legacy core systems and launch, operate, and scale modern banking services from the cloud. Its product, Instafin, is built API-first around an open data model, an extensible architecture, and a native Model Context Protocol surface, exposing capabilities such as ledgers, transactions, deposits, cards, loans, and applications through stable, versioned APIs, webhooks, and event streams. Oradian is independently audited to SOC 2 and ISO 27001 and aligns to CBN, BSP, and OJK regulatory requirements.
image: https://oradian.com/oradian-og.jpg
layout: provider
modified: '2026-07-20'
name: Oradian
nav: Providers
network: true
overview: 'Oradian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Core Banking, Fintech, and Financial Services.


  Oradian''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 20.4
      score: 11.4
      weight: 0.15
    base: 15.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oradian/oradian-2026-08-07T190823.png
security:
- kind: domain-security
  name: Oradian Domain Security
  slug: oradian-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Oradian Trust Center
  slug: oradian-trust-center
  summary_line: SOC 2, ISO 27001
slug: oradian
tags:
- Company
- Banking
- Core Banking
- Fintech
- Financial Services
- Lending
- Microfinance
- Emerging Markets
website: https://oradian.com
---
