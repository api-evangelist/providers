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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://testlio.com/
- group: start
  title: ''
  type: Login
  url: https://platform.testlio.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.testlio.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://help.testlio.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.testlio.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.testlio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.testlio.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Testlio
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.testlio.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.testlio.com/
- group: auth
  href: https://artifacts.apis.io/testlio/security/testlio-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/testlio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/testlio/security/testlio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testlio-domain-security.yml
- group: build
  href: https://artifacts.apis.io/testlio/packages/testlio-packages.yml
  title: ''
  type: Packages
  url: packages/testlio-packages.yml
- group: agent
  href: https://artifacts.apis.io/testlio/llms/testlio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/testlio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/testlio/terms/testlio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/testlio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/testlio/privacy/testlio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/testlio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/testlio/compliance/testlio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/testlio-compliance.yml
- group: other
  href: https://artifacts.apis.io/testlio/eligibility/testlio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/testlio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/testlio/ai-preferences/testlio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/testlio-ai-preferences.yml
created: '2026-07-17'
description: Testlio is a managed software testing and quality assurance company that pairs a global, vetted community of expert testers with a testing-management platform (powered by its Leo AI Engine) to deliver on-demand manual, automated, functional, regression, payments, localization, accessibility, usability, and AI testing across web, mobile, streaming, and voice experiences. Founded in Estonia and headquartered in Austin, Texas, Testlio is a Techstars-backed company serving enterprise engineering and QA teams. It exposes no public REST API; the platform integrates with engineering toolchains (Jira, GitHub, Azure DevOps, GitLab, TestRail, Xray, Slack, BrowserStack, SauceLabs, Playwright) and ships first-party CI/CD integrations, including a CircleCI orb and a Jenkins plugin, alongside a documented Trust Center.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/testlio.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.testlio.com over HTTP.
  name: Testlio MCP Server
  slug: testlio
modified: '2026-07-21'
name: Testlio
nav: Providers
network: true
overview: 'Testlio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Testing, Quality Assurance, QA, and Software Testing.


  Testlio''s developer surface includes support, documentation, engineering blog, and 16 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/testlio/testlio-2026-09-02T163233.png
security:
- kind: domain-security
  name: Testlio Domain Security
  slug: testlio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Testlio Trust Center
  slug: testlio-trust-center
  summary_line: ISO/IEC 27001:2022, SOC 2 Type 2
slug: testlio
tags:
- Company
- Testing
- Quality Assurance
- QA
- Software Testing
- Crowdsourced Testing
- Test Automation
- Mobile App Testing
- DevOps
website: https://testlio.com/
---
