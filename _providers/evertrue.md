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
  href: https://artifacts.apis.io/evertrue/well-known/evertrue-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/evertrue-status-security.txt
- group: agent
  href: https://artifacts.apis.io/evertrue/well-known/evertrue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evertrue-well-known.yml
- group: other
  href: https://artifacts.apis.io/evertrue/hosts/evertrue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evertrue-hosts.yml
- group: build
  href: https://artifacts.apis.io/evertrue/integrations/evertrue-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/evertrue-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/evertrue/vendors/evertrue-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evertrue-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.evertrue.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.evertrue.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.evertrue.com/t/p8hc02b/lesson-1-getting-started
- group: company
  title: ''
  type: Website
  url: https://www.evertrue.com/
- group: start
  title: ''
  type: Login
  url: https://accounts.evertrue.com/
- group: operate
  title: ''
  type: Support
  url: https://www.evertrue.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.evertrue.com/
- group: company
  title: ''
  type: Blog
  url: https://www.evertrue.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evertrue
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evertrue.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evertrue.com/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://help.evertrue.com/category/guides
- group: agent
  href: https://artifacts.apis.io/evertrue/llms/evertrue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evertrue-llms.txt
- group: auth
  href: https://artifacts.apis.io/evertrue/security/evertrue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evertrue-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/evertrue/terms/evertrue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evertrue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evertrue/privacy/evertrue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evertrue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evertrue/eligibility/evertrue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evertrue-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evertrue/ai-preferences/evertrue-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evertrue-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evertrue/data-license/evertrue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evertrue-data-license.yml
coverage:
  checked: '2026-10-20'
  detail: EverTrue's api.evertrue.com answers its GraphQL endpoint with 401 and its root and /openapi.json with a 504, and neither help.evertrue.com nor the github.com/evertrue org publishes a contract, SDK or developer reference.
  evidence:
  - status: 401
    url: https://api.evertrue.com/graphql
  - status: 504
    url: https://api.evertrue.com/openapi.json
  - status: 200
    url: https://help.evertrue.com/
  reason: customer-only-docs
  state: gated
created: '2026-07-17'
description: 'EverTrue is a donor experience and fundraising platform for nonprofit, higher-education, and healthcare advancement teams, serving more than 13,000 teams. Its product suite spans AI-driven prospect identification and research (Signal, DonorSearch), donor outreach and stewardship (ThankView personalized video, Pledgemine direct mail), and endowment reporting (Balance, Impact, ODDER). EverTrue integrates with advancement CRMs such as Blackbaud Raiser''s Edge NXT via an automated data sync. EverTrue operates as a closed B2B SaaS: it runs internal REST APIs behind its iOS, Android, and single-page web applications but does not publish a public developer portal, OpenAPI specification, or self-serve API program. Backed by Bain Capital Ventures and Techstars.'
image: https://www.evertrue.com/wp-content/uploads/2026/01/New-Evertrue-logoHomepage-A.png
layout: provider
modified: '2026-07-19'
name: EverTrue
nav: Providers
network: true
overview: 'EverTrue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Fundraising, Non-Profit, and Donor Management.


  EverTrue''s developer surface includes getting-started guide, support, engineering blog, documentation, and 20 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.13
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evertrue/evertrue-2026-08-07T165040.png
security:
- kind: domain-security
  name: EverTrue Domain Security
  slug: evertrue-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evertrue
tags:
- Company
- Ai Apps
- Fundraising
- Non-Profit
- Donor Management
- Higher Education
- Advancement
- Prospect Research
- Stewardship
website: https://www.evertrue.com/
---
