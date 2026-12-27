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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://ridecell.com
- group: company
  title: ''
  type: Blog
  url: https://ridecell.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ridecell
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ridecell.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ridecell.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://ridecell.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://ridecell.com/security/
- group: auth
  href: https://artifacts.apis.io/ridecell/security/ridecell-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ridecell-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ridecell/security/ridecell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ridecell-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ridecell/security/ridecell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ridecell-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ridecell/llms/ridecell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ridecell-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ridecell/terms/ridecell-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ridecell-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ridecell/privacy/ridecell-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ridecell-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ridecell/eligibility/ridecell-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ridecell-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ridecell/ai-preferences/ridecell-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ridecell-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ridecell/data-license/ridecell-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ridecell-data-license.yml
created: '2026-07-17'
description: Ridecell is an AI-powered asset intelligence and orchestration platform for automotive leasing, fleet, and finance companies. Its five intelligence modules (Client, Spend, Supplier, Asset, and Operational Intelligence) and the "Maya" AI agent monitor fleets, flag invoice overcharges, track garage/supplier performance, optimize vehicle remarketing and residual value, and resolve idle-vehicle inefficiencies. The platform processes 12M+ events daily across 500K+ assets, 100+ connected systems, and 14+ countries. It was surfaced as a portfolio company of Initialized Capital. Ridecell does not currently publish a public developer API, OpenAPI specification, or SDK; this profile captures its public information, security, and compliance surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ridecell.png
layout: provider
modified: '2026-07-21'
name: Ridecell
nav: Providers
network: true
overview: 'Ridecell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, Fleet Management, Mobility, and Automotive.


  Ridecell''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 16.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 18.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ridecell/ridecell-2026-10-11T125255.png
security:
- kind: domain-security
  name: Ridecell Domain Security
  slug: ridecell-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ridecell Vulnerability Disclosure
  slug: ridecell-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Ridecell Trust Center
  slug: ridecell-trust-center
  summary_line: AICPA SOC for Service Organizations, IBM Cloud for Financial Services Validated
slug: ridecell
tags:
- Company
- Enterprise Saas
- Fleet Management
- Mobility
- Automotive
- Artificial Intelligence
- Asset Intelligence
- Automation
website: https://ridecell.com
---
