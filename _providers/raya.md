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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/raya/security/raya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rayatheapp.com/
- group: company
  title: ''
  type: About
  url: https://www.rayatheapp.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rayatheapp.com/membership
- group: start
  title: ''
  type: SignUp
  url: https://www.rayatheapp.com/app/apply
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rayatheapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rayatheapp.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:contact@rayatheapp.com
- group: company
  title: ''
  type: Careers
  url: https://rayatheapp.com/careers
- group: company
  title: ''
  type: Jobs
  url: https://jobs.lever.co/raya/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RayaTheApp
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/raya
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rayatheapp
- group: agent
  href: https://artifacts.apis.io/raya/llms/raya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raya-llms.txt
- group: commercial
  href: https://artifacts.apis.io/raya/terms/raya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/raya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/raya/privacy/raya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/raya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/raya/eligibility/raya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/raya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/raya/ai-preferences/raya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/raya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/raya/data-license/raya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/raya-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rayatheapp/ios-simulator-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rayatheapp/dbt-agent-skills
created: '2026-08-02'
description: 'Raya (legal entity Raya App Inc) is a private, membership-based global community for dating, friendship, and professional networking, founded by Daniel Gendelman in 2014 and launched in February 2015 out of Los Angeles, California. Membership is application-only: applications are reviewed on an ongoing basis by a global committee, an Instagram handle is required for identity verification, and accepted members choose a 1, 6, or 12 month paid subscription. The product is iOS-only (App Store id 957215308, minimum iOS 17.0) and is known for photo-slideshow profiles set to music, screenshot detection, and a community drawn heavily from creative industries. Public sources report roughly $15.5M raised from investors including Cowboy Ventures, Dreamers VC and S32, and the company appears on secondary marketplaces such as Forge Global and EquityZen. It is a consumer application company, not an API provider: enrichment probed rayatheapp.com, raya.co, api.rayatheapp.com, api.raya.co and
  icecream.rayatheapp.com and found no developer portal, no documentation, no OpenAPI/GraphQL/AsyncAPI contract, no MCP server, and no A2A agent card. The api.rayatheapp.com host is a private first-party mobile backend that returns 404 to every unauthenticated path. This profile is identity-only pending a public API surface.'
image: https://is1-ssl.mzstatic.com/image/thumb/Purple211/v4/77/6f/1c/776f1cab-941a-a60e-9a13-8cee1a625276/AppIcon-0-0-1x_U007ephone-0-1-0-0-sRGB-85-220.png/512x512bb.jpg
layout: provider
modified: '2026-08-02'
name: Raya
nav: Providers
network: true
overview: 'Raya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Social Network, Dating, and Community.


  Raya''s developer surface includes pricing, signup flow, support, and 18 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 10.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raya/raya-2026-09-02T152933.png
security:
- kind: domain-security
  name: Raya Domain Security
  slug: raya-domain-security
  summary_line: TLSv1.3 · DMARC
slug: raya
tags:
- Company
- Consumer
- Social Network
- Dating
- Community
- Membership
- Mobile
- iOS
- Subscription
- Los Angeles
website: https://www.rayatheapp.com/
---
