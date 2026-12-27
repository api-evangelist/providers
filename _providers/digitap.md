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
api_count: 1
apis:
- description: Provides insights on customers' financial profile by evaluating bank statements, useful for digital lenders in fraud detection and underwriting.
  name: Bank Statement Analyzer API
  slug: bank-statement-analyzer-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/digitap/hosts/digitap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digitap-hosts.yml
- group: other
  href: https://artifacts.apis.io/digitap/vendors/digitap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digitap-vendors.yml
- group: auth
  href: https://artifacts.apis.io/digitap/security/digitap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://digitap.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.digitap.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.digitap.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.digitap.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.digitap.ai/get-a-demo.html
- group: operate
  title: ''
  type: Support
  url: https://www.digitap.ai/contact-us.html
- group: company
  title: ''
  type: Blog
  url: https://blog.digitap.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/digitap
- group: start
  title: ''
  type: SignUp
  url: https://www.digitap.ai/get-a-demo.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitap.ai/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitap.ai/privacy-policy.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/digitap/workspace
- group: commercial
  href: https://artifacts.apis.io/digitap/terms/digitap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digitap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digitap/privacy/digitap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digitap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digitap/eligibility/digitap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digitap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/digitap/ai-preferences/digitap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/digitap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/digitap/data-license/digitap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digitap-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: The provider's documentation pages are HTML only and no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 404
    url: https://api.digitap.ai/openapi.json
  - status: 200
    url: https://www.digitap.ai/bank-statement-analyzer-api.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: Digitap.AI provides an AI‑powered end‑to‑end API platform tailored for banking and fintech institutions. Their solutions include expense management, account aggregation, alternate data suites, onboarding, bank statement analysis, PAN verification, and mobile number verification. Founded with a vision to deliver cutting‑edge artificial intelligence and machine learning SaaS solutions, Digitap serves financial services, fintechs, and related enterprises, offering tools that automate risk management, scorecards, and data enrichment to streamline operations and improve decision‑making.
image: https://www.digitap.ai/assets/images/ai-driven-solutions.png
layout: provider
modified: '2026-10-20'
name: Digitap.AI
nav: Providers
network: true
overview: 'Digitap.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Fintech, Artificial Intelligence, and Software-as-a-Service.


  Digitap.AI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 14 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 20.4
      score: 8.2
      weight: 0.15
    base: 24.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 22.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digitap/digitap-2026-11-03T130726.png
security:
- kind: domain-security
  name: Digitap.AI Domain Security
  slug: digitap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digitap
tags:
- Company
- Banking
- Fintech
- Artificial Intelligence
- Software-as-a-Service
website: https://digitap.ai/
---
