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
  href: https://artifacts.apis.io/cresset-capital/llms/cresset-capital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cresset-capital-llms.txt
- group: other
  href: https://artifacts.apis.io/cresset-capital/hosts/cresset-capital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cresset-capital-hosts.yml
- group: other
  href: https://artifacts.apis.io/cresset-capital/vendors/cresset-capital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cresset-capital-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://cressetcapital.com/family-office-services/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cressetcapital.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cressetcapital.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://cressetcapital.com/articles/news/
- group: other
  title: ''
  type: Leadership
  url: https://cressetcapital.com/about/team/
- group: auth
  href: https://artifacts.apis.io/cresset-capital/security/cresset-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cresset-capital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cressetcapital.com
- group: commercial
  href: https://artifacts.apis.io/cresset-capital/terms/cresset-capital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cresset-capital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cresset-capital/privacy/cresset-capital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cresset-capital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cresset-capital/eligibility/cresset-capital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cresset-capital-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cresset-capital/ai-preferences/cresset-capital-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cresset-capital-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cresset-capital/data-license/cresset-capital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cresset-capital-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: The company provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://cressetcapital.com
  reason: no-developer-program
  state: none
created: '2026-10-11'
description: Cresset is a trusted Family Office & Private Wealth Management Firm for Entrepreneurs, CEOs, Founders, and UHNW families. It offers holistic financial planning, private investments, tax and estate strategies, trust services, exit planning, and more, managing over $237B AUM/AUA as of 2026.
image: https://cressetcapital.com/wp-content/uploads/2025/02/Cresset-Home-Featured-Image.jpg
layout: provider
modified: '2026-10-11'
name: Cresset Capital
nav: Providers
network: true
overview: Cresset Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Family Office, Wealth Management, Private Banking, and Trust Services.
random_paper: 20
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 13.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cresset-capital/cresset-capital-2026-11-03T125603.png
security:
- kind: domain-security
  name: Cresset Capital Domain Security
  slug: cresset-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cresset-capital
tags:
- Company
- Family Office
- Wealth Management
- Private Banking
- Trust Services
website: https://cressetcapital.com
---
