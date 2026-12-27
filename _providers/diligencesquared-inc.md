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
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.diligencesquared.com/blog
- group: auth
  href: https://artifacts.apis.io/diligencesquared-inc/security/diligencesquared-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diligencesquared-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.diligencesquared.com
- group: start
  title: ''
  type: SignUp
  url: https://app.diligencesquared.com/login
- group: start
  title: ''
  type: Login
  url: https://app.diligencesquared.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.diligencesquared.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.diligencesquared.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.diligencesquared.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/diligencesquared
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.diligencesquared.com/
- group: commercial
  href: https://artifacts.apis.io/diligencesquared-inc/terms/diligencesquared-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/diligencesquared-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/diligencesquared-inc/privacy/diligencesquared-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/diligencesquared-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/diligencesquared-inc/compliance/diligencesquared-inc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/diligencesquared-inc-compliance.yml
- group: other
  href: https://artifacts.apis.io/diligencesquared-inc/eligibility/diligencesquared-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/diligencesquared-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/diligencesquared-inc/ai-preferences/diligencesquared-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/diligencesquared-inc-ai-preferences.yml
created: '2026-07-17'
description: DiligenceSquared is an AI-powered commercial due diligence and market research platform serving private equity firms, credit investors, and corporate clients. It deploys AI voice agents to run hundreds of simultaneous investor-grade expert interviews, then organizes the findings into structured, fully source-traceable market intelligence for investment decision-making. Backed by Y Combinator, the company operates a customer web application at app.diligencesquared.com and publishes a Vanta-hosted trust center. As of this enrichment pass it exposes no public developer API, OpenAPI, SDK, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/diligencesquared-inc.png
layout: provider
mcp_servers:
- description: Remote MCP server at platform.diligencesquared.com over HTTP.
  name: Diligencesquared MCP Server
  slug: diligencesquared-inc
modified: '2026-10-06'
name: Diligencesquared
nav: Providers
network: true
overview: 'Diligencesquared is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Due Diligence, Market Research, Private Equity, and Artificial Intelligence.


  Diligencesquared''s developer surface includes engineering blog, signup flow, support, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.23
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/diligencesquared-inc/diligencesquared-inc-2026-07-25T212033.png
security:
- kind: domain-security
  name: Diligencesquared Domain Security
  slug: diligencesquared-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: diligencesquared-inc
tags:
- Company
- Due Diligence
- Market Research
- Private Equity
- Artificial Intelligence
- AI Agents
- Investment Research
- Y Combinator
website: https://www.diligencesquared.com
---
