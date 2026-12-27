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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Appraisily services
  name: Appraisily API
  slug: appraisily-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/appraisily-com/llms/appraisily-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appraisily-com-llms.txt
- group: other
  href: https://artifacts.apis.io/appraisily-com/hosts/appraisily-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appraisily-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/appraisily-com/vendors/appraisily-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appraisily-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appraisily.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appraisily.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://appraisily.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Appraisily
- group: auth
  href: https://artifacts.apis.io/appraisily-com/security/appraisily-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appraisily-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appraisily.com/
- group: docs
  title: ''
  type: Documentation
  url: https://appraisily.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://appraisily.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://appraisily.com/contact
- group: company
  title: ''
  type: Blog
  url: https://appraisily.com/articles/
- group: commercial
  href: https://artifacts.apis.io/appraisily-com/terms/appraisily-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appraisily-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appraisily-com/privacy/appraisily-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appraisily-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appraisily-com/eligibility/appraisily-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/appraisily-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/appraisily-com/ai-preferences/appraisily-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/appraisily-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/appraisily-com/data-license/appraisily-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appraisily-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appraisily/design-mockup-loop-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appraisily/claude-characters
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appraisily/appraisily-mcp
coverage:
  checked: '2026-11-01'
  detail: API reference page exists but no OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found.
  evidence:
  - status: 200
    url: https://appraisily.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Appraisily provides online art and antique appraisal services, offering signed appraisal reports for items such as artwork, antiques, jewelry, watches, furniture, and collectibles. Users can upload photos, receive professional valuations, and obtain documentation for insurance, tax, donation, or resale purposes. The platform combines expert appraisers with AI tools to deliver accurate market research and valuation reports.
image: https://assets.appraisily.com/assets/static/homepage-20260423/hero/studio-authority-home-og-1200x630.jpg
layout: provider
modified: '2026-11-01'
name: Appraisily
nav: Providers
network: true
overview: 'Appraisily is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Art, Antiques, Appraisal, Valuation, and E-Commerce.


  Appraisily''s developer surface includes documentation, pricing, support, engineering blog, and 17 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 19.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.35
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appraisily-com/appraisily-com-2026-12-08T192653.png
security:
- kind: domain-security
  name: Appraisily Domain Security
  slug: appraisily-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: appraisily-com
tags:
- Art
- Antiques
- Appraisal
- Valuation
- E-Commerce
website: https://appraisily.com/
---
