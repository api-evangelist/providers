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
- group: auth
  href: https://artifacts.apis.io/clearscore/security/clearscore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearscore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clearscore.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.clearscore.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clearscore.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clearscore
- group: company
  title: ''
  type: Blog
  url: https://www.clearscore.com/learn
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearscore.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearscore.com/terms
- group: agent
  href: https://artifacts.apis.io/clearscore/llms/clearscore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearscore-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clearscore/terms/clearscore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clearscore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clearscore/privacy/clearscore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clearscore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clearscore/eligibility/clearscore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clearscore-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clearscore/ai-preferences/clearscore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clearscore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clearscore/data-license/clearscore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clearscore-data-license.yml
created: '2026-07-17'
description: ClearScore is a London-founded fintech (2015) that gives consumers free access to their credit score and report and matches them to financial products — credit cards, loans, car finance, insurance and more — through a personalised financial marketplace. It also runs ClearScore Protect (dark-web identity monitoring), DriveScore (driving-behaviour scoring) and Open Banking features, and operates across the UK, South Africa, Australia, Canada and New Zealand. Its B2B arm, ClearScore Connect, exposes credit-data and eligibility services to partner lenders through a partner-gated developer portal (docs.clearscore.com). Backed by QED Investors. This profile was surfaced as a QED portfolio company and enriched by the API Evangelist pipeline; ClearScore's developer API is documented behind a password-gated ReadMe.io portal, so no public OpenAPI or machine-readable spec could be captured.
image: https://files.readme.io/4bbf0ba-ColourBlack-1.svg
layout: provider
modified: '2026-07-18'
name: Clearscore
nav: Providers
network: true
overview: 'Clearscore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Credit, Credit Score, Fintech, and Financial Services.


  Clearscore''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 13.1
  provenance: null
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
screenshot: https://apis.io/screenshots/clearscore/clearscore-2026-07-25T205553.png
security:
- kind: domain-security
  name: Clearscore Domain Security
  slug: clearscore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: clearscore
tags:
- Company
- Credit
- Credit Score
- Fintech
- Financial Services
- Consumer Credit
- Open Banking
- Identity Protection
website: https://www.clearscore.com
---
