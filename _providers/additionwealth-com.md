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
api_count: 1
apis:
- description: API for Addition's financial guidance platform, documented at the resources page.
  name: Addition Wealth API
  slug: addition-wealth-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/additionwealth-com/hosts/additionwealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/additionwealth-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://addable.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://addable.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://addable.com/company/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/additionwealth
- group: auth
  href: https://artifacts.apis.io/additionwealth-com/security/additionwealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/additionwealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://addable.com/
coverage:
  checked: '2026-12-07'
  detail: Documentation pages are public but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://addable.com/resources
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Addition provides an AI-native financial guidance platform for financial institutions, helping banks, insurance companies, wealth managers, and other financial entities deliver personalized financial wellness education and guidance to their customers through advanced AI-driven tools and services. The company focuses on integrating AI capabilities into financial advice, aiming to improve customer engagement and financial outcomes.
image: https://framerusercontent.com/images/6XE95IyaxFvAUrwwwmxQGyMsFM.png
layout: provider
modified: '2026-12-06'
name: Addition
nav: Providers
network: true
overview: Addition is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Financial Guidance, Financial Institutions, Wealth Management, and Employee Benefits.
random_paper: 13
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 9.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/additionwealth-com/additionwealth-com-2026-12-08T091100.png
security:
- kind: domain-security
  name: Addition Domain Security
  slug: additionwealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: additionwealth-com
tags:
- Artificial Intelligence
- Financial Guidance
- Financial Institutions
- Wealth Management
- Employee Benefits
- Retirement
- Insurance
website: https://addable.com/
---
